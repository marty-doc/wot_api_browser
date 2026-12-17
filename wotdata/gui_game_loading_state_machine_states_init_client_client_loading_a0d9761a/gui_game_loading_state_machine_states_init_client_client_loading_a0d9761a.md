# gui.game_loading.state_machine.states.init_client.client_loading runtime API

- Module: gui.game_loading.state_machine.states.init_client.client_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:20Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.init_client.client_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "ClientLoadingProgressStateComponent", 
    "ClientLoadingSlideState", 
    "ClientLoadingState", 
    "ClientLoadingStatusTextStateComponent", 
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "MilestoneStatusTextStateComponent", 
    "ProgressBarStateComponent", 
    "SlideState", 
    "StateFlags", 
    "TickingMode", 
    "_logger", 
    "game_loading_bindings", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates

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

### gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_increaseProgress", 
    "_increaseTicks", 
    "_stepsBegin"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent._increaseProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent._increaseTicks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingSlideState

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

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "mainState"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState.configure

- Kind: method
- Signature: (self, preferences, images, milestonesSettings, progressSetting, viewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "preferences", 
      "images", 
      "milestonesSettings", 
      "progressSetting", 
      "viewSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/client_loading.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState.mainState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState"
}

### gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingStatusTextStateComponent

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

### gui.game_loading.state_machine.states.init_client.client_loading.GameLoadingStates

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

### gui.game_loading.state_machine.states.init_client.client_loading.ImageViewSettingsModel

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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent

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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._onMilestoneReached

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._onMilestoneTypeChanged

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._setStatus

- Kind: method
- Signature: (newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_calcProgress", 
    "_calcProgressMax", 
    "_increaseProgress", 
    "_increaseTicks", 
    "_isLimitReached", 
    "_onExited", 
    "_preferences", 
    "_progress", 
    "_progressLimit", 
    "_progressMax", 
    "_saveProgressMax", 
    "_setInitialProgress", 
    "_setProgress", 
    "_settings", 
    "_task", 
    "_ticks"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._calcProgress

- Kind: method
- Signature: (self, percent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "percent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._calcProgressMax

- Kind: method
- Signature: (self, ticks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ticks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._increaseProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._increaseTicks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._isLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._saveProgressMax

- Kind: method
- Signature: (self, progressMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressMax"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._setInitialProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._setProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState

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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState._view

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState"
}

### gui.game_loading.state_machine.states.init_client.client_loading.SlideState.setImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading.SlideState", 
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

### gui.game_loading.state_machine.states.init_client.client_loading.StateFlags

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

### gui.game_loading.state_machine.states.init_client.client_loading.TickingMode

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

### gui.game_loading.state_machine.states.init_client.client_loading._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.BaseGroupTickingStates — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent._increaseProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent._increaseTicks (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingProgressStateComponent — INHERITS → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingSlideState — INHERITS → gui.game_loading.state_machine.states.slide.SlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ClientLoadingStatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._onMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._onMilestoneTypeChanged (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._setStatus (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.MilestoneStatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._calcProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._calcProgressMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._increaseProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._increaseTicks (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._isLimitReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._saveProgressMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._setInitialProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._setProgress (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.ProgressBarStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.init_client.client_loading.SlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.init_client.client_loading.SlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading.SlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.client_loading — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:20Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 47 relationships.
