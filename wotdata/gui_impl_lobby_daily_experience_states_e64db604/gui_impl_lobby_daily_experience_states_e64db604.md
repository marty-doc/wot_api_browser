# gui.impl.lobby.daily_experience.states runtime API

- Module: gui.impl.lobby.daily_experience.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:22Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.impl.lobby.daily_experience.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DailyExperienceState", 
    "DailyExperienceView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

### gui.impl.lobby.daily_experience.states.DailyExperienceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

### gui.impl.lobby.daily_experience.states.DailyExperienceState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/states.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_DailyExperienceView__gameSession", 
    "_DailyExperienceView__itemsCache", 
    "_DailyExperienceView__lobbyContext", 
    "_DailyExperienceView__onClose", 
    "_DailyExperienceView__onServerSettingsChange", 
    "_DailyExperienceView__onWotPlusChange", 
    "_DailyExperienceView__onWotPlusDetailsBtnClick", 
    "_DailyExperienceView__onWotPlusSubscribeBtnClick", 
    "_DailyExperienceView__onWotPremiumDetailsBtnClick", 
    "_DailyExperienceView__onWotPremiumUpgradeBtnClick", 
    "_DailyExperienceView__updateViewModel", 
    "_DailyExperienceView__wotPlusController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onPremiumNotify", 
    "_onStatsUpdated", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onPremiumNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onStatsUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/daily_experience_view.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.DailyExperienceView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._focusView

- Kind: method
- Signature: (self, view, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "view", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadParams

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.LobbyStateDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.daily_experience.states.SubScopeTopLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.impl.lobby.daily_experience.states.registerStates

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/states.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.daily_experience.states.registerTransitions

- Kind: function
- Signature: (machine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "machine"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/daily_experience/states.py", 
    "first_line": 18, 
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

- gui.impl.lobby.daily_experience.states.DailyExperienceState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceState — INHERITS → gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onClose (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._getEvents (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._initialize (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.DailyExperienceView._onStatsUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — DECLARES_PROPERTY → gui.impl.lobby.daily_experience.states.DailyExperienceView.viewModel (Runtime property descriptor)
- gui.impl.lobby.daily_experience.states.DailyExperienceView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.LobbyStateDescription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState — DECLARES_METHOD → gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.states — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:22Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
