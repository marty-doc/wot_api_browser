# gui.game_loading.loading runtime API

- Module: gui.game_loading.loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:09Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.game_loading.loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GameLoadingPreferences", 
    "GameLoadingSettings", 
    "GameLoadingStateMachine", 
    "LOG_CURRENT_EXCEPTION", 
    "WWISE", 
    "_g_Loader", 
    "_logger", 
    "game_loading_bindings", 
    "getLoader", 
    "initialize", 
    "inspect", 
    "loggers", 
    "startSound", 
    "step", 
    "tick", 
    "typing"
  ]
}

### gui.game_loading.loading.GameLoadingPreferences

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

### gui.game_loading.loading.GameLoadingPreferences.getLoadingMax

- Kind: method
- Signature: (self, slideID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingPreferences", 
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

### gui.game_loading.loading.GameLoadingPreferences.setLoadingMax

- Kind: method
- Signature: (self, slideID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingPreferences", 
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

### gui.game_loading.loading.GameLoadingSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ageRatingPath", 
    "_getAgeRatingPath", 
    "_getLoadingTypeSection", 
    "_getStateViewSettings", 
    "_lang", 
    "_settings", 
    "getCdnCacheDefaults", 
    "getClientLoadingStateViewSettings", 
    "getLoginNextSlideDuration", 
    "getLoginStateViewSettings", 
    "getLogos", 
    "getPlayerLoadingStateViewSettings", 
    "getProgressMilestones", 
    "getProgressSettingsByType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.loading.GameLoadingSettings._getAgeRatingPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings._getLoadingTypeSection

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings._getStateViewSettings

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getCdnCacheDefaults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getClientLoadingStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getLoginNextSlideDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getLoginStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getLogos

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getPlayerLoadingStateViewSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getProgressMilestones

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingSettings.getProgressSettingsByType

- Kind: method
- Signature: (self, loadingType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadingType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/settings.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.GameLoadingStateMachine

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

### gui.game_loading.loading.GameLoadingStateMachine.configure

- Kind: method
- Signature: (self, preferences, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.idle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.isGameLoadingComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

### gui.game_loading.loading.GameLoadingStateMachine.isLoading

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine"
}

### gui.game_loading.loading.GameLoadingStateMachine.loginScreen

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.playerLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.post

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.setGameLoadingComplete

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.tick

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.GameLoadingStateMachine.wait

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.loading.GameLoadingStateMachine", 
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

### gui.game_loading.loading.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading._logger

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

### gui.game_loading.loading.getLoader

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/loading.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.initialize

- Kind: function
- Signature: (preferences, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "preferences", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/loading.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.startSound

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/loading.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.step

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/loading.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.loading.tick

- Kind: function
- Signature: (stepNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stepNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/loading.py", 
    "first_line": 36, 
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

- gui.game_loading.loading.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.loading.GameLoadingPreferences.getLoadingMax (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.loading.GameLoadingPreferences.setLoadingMax (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingPreferences — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings._getAgeRatingPath (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings._getLoadingTypeSection (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings._getStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getCdnCacheDefaults (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getClientLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getLoginNextSlideDuration (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getLoginStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getLogos (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getPlayerLoadingStateViewSettings (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getProgressMilestones (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — DECLARES_METHOD → gui.game_loading.loading.GameLoadingSettings.getProgressSettingsByType (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.configure (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.idle (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.loginScreen (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.onConnected (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.onDisconnected (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.playerLoading (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.post (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.setGameLoadingComplete (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.stop (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.tick (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_METHOD → gui.game_loading.loading.GameLoadingStateMachine.wait (Runtime class dictionary)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_PROPERTY → gui.game_loading.loading.GameLoadingStateMachine.isGameLoadingComplete (Runtime property descriptor)
- gui.game_loading.loading.GameLoadingStateMachine — DECLARES_PROPERTY → gui.game_loading.loading.GameLoadingStateMachine.isLoading (Runtime property descriptor)
- gui.game_loading.loading.GameLoadingStateMachine — INHERITS → frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_loading.loading — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.loading — IMPORTS → WWISE (Runtime module namespace reference)
- gui.game_loading.loading — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.loading — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.loading — IMPORTS → inspect (Runtime module namespace reference)
- gui.game_loading.loading — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:09Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
