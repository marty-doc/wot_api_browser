# gui.game_loading.state_machine.states.transitions runtime API

- Module: gui.game_loading.state_machine.states.transitions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:22Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.transitions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientInitToPlayerLoadingTransition", 
    "GameLoadingStatesEvents", 
    "IdleTransition", 
    "LocalSlideModel", 
    "LoginScreenToPlayerLoadingTransition", 
    "LoginScreenTransition", 
    "LoginScreenTransitionWithLastShownImage", 
    "PlayerLoadingTransition", 
    "PlayerLoadingTransitionWithLastShownImage", 
    "SourceToSingleTargetTransition", 
    "StringEventTransition", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition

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

### gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition._getMinShowTime

- Kind: method
- Signature: (self, source, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition", 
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

### gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents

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

### gui.game_loading.state_machine.states.transitions.IdleTransition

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

### gui.game_loading.state_machine.states.transitions.LocalSlideModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

### gui.game_loading.state_machine.states.transitions.LocalSlideModel.historyKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.transitions.LocalSlideModel"
}

### gui.game_loading.state_machine.states.transitions.LocalSlideModel.isDownloaded

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LocalSlideModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/models.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition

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

### gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition._getMinShowTime

- Kind: method
- Signature: (self, source, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition", 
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

### gui.game_loading.state_machine.states.transitions.LoginScreenTransition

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

### gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage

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

### gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage", 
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

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition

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

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_apply", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition"
  ]
}

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage", 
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
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._getMinShowTime

- Kind: method
- Signature: (self, source, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage", 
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
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_apply", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition._apply

- Kind: method
- Signature: (self, event, source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition", 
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
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/transitions.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions.StringEventTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.game_loading.state_machine.states.transitions.StringEventTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.transitions.StringEventTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.transitions._logger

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

- gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.IdleTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel — DECLARES_PROPERTY → gui.game_loading.state_machine.states.transitions.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel — INHERITS → gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage — INHERITS → gui.game_loading.state_machine.states.transitions.LoginScreenTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage — INHERITS → gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition — INHERITS → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition — INHERITS → frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.StringEventTransition — DECLARES_METHOD → gui.game_loading.state_machine.states.transitions.StringEventTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.StringEventTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.transitions — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.transitions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:22Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 25 relationships.
