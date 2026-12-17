# gui.game_loading.state_machine.machine runtime API

- Module: gui.game_loading.state_machine.machine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:16Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.machine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "BaseTickingState", 
    "CdnImagesResources", 
    "ClientInitState", 
    "ClientInitToPlayerLoadingTransition", 
    "DEFAULT_WAITING_TIMEOUT", 
    "GameLoadingStateMachine", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "IdleState", 
    "IdleTransition", 
    "LoadingTypes", 
    "LocalResources", 
    "LoginScreenState", 
    "LoginScreenToPlayerLoadingTransition", 
    "LoginScreenTransition", 
    "LoginScreenTransitionWithLastShownImage", 
    "PlayerLoadingState", 
    "PlayerLoadingTransition", 
    "StateMachine", 
    "StringEvent", 
    "_ifNotRunning", 
    "_logger", 
    "loggers", 
    "typing", 
    "wg_async", 
    "wraps"
  ]
}

### gui.game_loading.state_machine.machine.BaseGroupTickingStates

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

### gui.game_loading.state_machine.machine.BaseGroupTickingStates.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseGroupTickingStates", 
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

### gui.game_loading.state_machine.machine.BaseTickingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_isSelfTicking", 
    "_nextTickTime", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_runSelfTick", 
    "_runTick", 
    "_start", 
    "_startTicker", 
    "_stepNumber", 
    "_stop", 
    "_stopTicker", 
    "_stopped", 
    "_task", 
    "_ticker", 
    "_tickingMode", 
    "clear", 
    "manualTick", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.machine.BaseTickingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._runSelfTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._runTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._startTicker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._stop

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._stopTicker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState", 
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
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.BaseTickingState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

### gui.game_loading.state_machine.machine.CdnImagesResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_cdnCacheMgr", 
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

### gui.game_loading.state_machine.machine.CdnImagesResources.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.CdnImagesResources.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.CdnImagesResources.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.CdnImagesResources.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/images.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.ClientInitState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_clientLoadingState", 
    "_clientLoadingStubState", 
    "_logosLoadingState", 
    "addTransitionToGroupState", 
    "configure"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

### gui.game_loading.state_machine.machine.ClientInitState._clientLoadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

### gui.game_loading.state_machine.machine.ClientInitState._clientLoadingStubState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

### gui.game_loading.state_machine.machine.ClientInitState._logosLoadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

### gui.game_loading.state_machine.machine.ClientInitState.addTransitionToGroupState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitionFactory", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.ClientInitState.configure

- Kind: method
- Signature: (self, preferences, logos, clientLoadingImages, milestonesSettings, clientLoadingProgressSetting, clientLoadingViewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "preferences", 
      "logos", 
      "clientLoadingImages", 
      "milestonesSettings", 
      "clientLoadingProgressSetting", 
      "clientLoadingViewSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/init_client/__init__.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
  ]
}

### gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition._getMinShowTime

- Kind: method
- Signature: (self, source, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "source", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.DEFAULT_WAITING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Node__counter", 
    "_cdnImages", 
    "_isGameLoadingComplete", 
    "_logos", 
    "configure", 
    "idle", 
    "isGameLoadingComplete", 
    "isLoading", 
    "loginScreen", 
    "onConnected", 
    "onDisconnected", 
    "playerLoading", 
    "post", 
    "setGameLoadingComplete", 
    "stop", 
    "tick", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.configure

- Kind: method
- Signature: (self, preferences, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preferences", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.idle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.isGameLoadingComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.isLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.loginScreen

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.playerLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.post

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.setGameLoadingComplete

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.tick

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine", 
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

### gui.game_loading.state_machine.machine.GameLoadingStates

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

### gui.game_loading.state_machine.machine.GameLoadingStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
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

### gui.game_loading.state_machine.machine.IdleState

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
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.machine.IdleState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.IdleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/idle.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.IdleTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gui.game_loading.state_machine.machine.LoadingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT", 
    "PLAYER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.state_machine.machine.LocalResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createIterator", 
    "_cycle", 
    "_iterator", 
    "_source", 
    "destroy", 
    "get", 
    "reset"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

### gui.game_loading.state_machine.machine.LocalResources._createIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LocalResources.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LocalResources.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LocalResources.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LoginScreenState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "_nextSlideDuration", 
    "_onEntered", 
    "nextSlideDuration"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

### gui.game_loading.state_machine.machine.LoginScreenState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/login_screen.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LoginScreenState.nextSlideDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenState"
}

### gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
  ]
}

### gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition._getMinShowTime

- Kind: method
- Signature: (self, source, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "source", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.LoginScreenTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

### gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_apply"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.LoginScreenTransition"
  ]
}

### gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "source", 
      "target"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.PlayerLoadingState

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

### gui.game_loading.state_machine.machine.PlayerLoadingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState", 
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

### gui.game_loading.state_machine.machine.PlayerLoadingState.configure

- Kind: method
- Signature: (self, preferences, images, progressSetting, milestonesSettings, viewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState", 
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

### gui.game_loading.state_machine.machine.PlayerLoadingState.mainState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

### gui.game_loading.state_machine.machine.PlayerLoadingState.progressState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

### gui.game_loading.state_machine.machine.PlayerLoadingState.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState", 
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

### gui.game_loading.state_machine.machine.PlayerLoadingState.statusTextState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

### gui.game_loading.state_machine.machine.PlayerLoadingTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

### gui.game_loading.state_machine.machine.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "root", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "states", 
      "flag", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine.StringEvent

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

### gui.game_loading.state_machine.machine.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.StringEvent"
}

### gui.game_loading.state_machine.machine._ifNotRunning

- Kind: function
- Signature: (result=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/machine.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.machine._logger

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

### gui.game_loading.state_machine.machine.wraps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/Lib/functools.py", 
    "first_line": 39, 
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

- gui.game_loading.state_machine.machine.BaseGroupTickingStates — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseGroupTickingStates — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.machine.BaseTickingState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.CdnImagesResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.CdnImagesResources.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.CdnImagesResources.get (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.CdnImagesResources.onConnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.CdnImagesResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources — INHERITS → gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.state_machine.machine.ClientInitState — DECLARES_METHOD → gui.game_loading.state_machine.machine.ClientInitState.addTransitionToGroupState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitState — DECLARES_METHOD → gui.game_loading.state_machine.machine.ClientInitState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.ClientInitState._clientLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.ClientInitState._clientLoadingStubState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.ClientInitState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.ClientInitState._logosLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.ClientInitState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.idle (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.loginScreen (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.onConnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.onDisconnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.playerLoading (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.post (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.setGameLoadingComplete (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.tick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.GameLoadingStateMachine.wait (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.GameLoadingStateMachine.isGameLoadingComplete (Runtime property descriptor)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.GameLoadingStateMachine.isLoading (Runtime property descriptor)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStatesEvents — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStatesEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.machine.IdleState — DECLARES_METHOD → gui.game_loading.state_machine.machine.IdleState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.IdleState — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.IdleTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoadingTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoadingTypes — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LocalResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.LocalResources._createIterator (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.LocalResources.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.LocalResources.get (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources — DECLARES_METHOD → gui.game_loading.state_machine.machine.LocalResources.reset (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources — INHERITS → gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenState — DECLARES_METHOD → gui.game_loading.state_machine.machine.LoginScreenState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LoginScreenState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.LoginScreenState.nextSlideDuration (Runtime property descriptor)
- gui.game_loading.state_machine.machine.LoginScreenState — INHERITS → gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage — DECLARES_METHOD → gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage — INHERITS → gui.game_loading.state_machine.states.transitions.LoginScreenTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.PlayerLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.PlayerLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.machine.PlayerLoadingState.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.PlayerLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.PlayerLoadingState.progressState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.PlayerLoadingState.statusTextState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.machine.PlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine._process (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.post (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.start (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — DECLARES_METHOD → gui.game_loading.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.machine.StringEvent — DECLARES_PROPERTY → gui.game_loading.state_machine.machine.StringEvent.token (Runtime property descriptor)
- gui.game_loading.state_machine.machine.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.game_loading.state_machine.machine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.machine — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.machine — IMPORTS → typing (Runtime module namespace reference)
- gui.game_loading.state_machine.machine — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:16Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 102 relationships.
