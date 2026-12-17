# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter runtime API

- Module: comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:11Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Comp7LightOptionalDevicesAssistantPresenter", 
    "OptionalDevicesAssistantPresenter", 
    "_Comp7LightOptionalDevicesObserver", 
    "_OptionalDevicesObserver", 
    "absolute_import", 
    "typing", 
    "visitor"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.Comp7LightOptionalDevicesAssistantPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptionalDevicesAssistantPresenter__onConfigModelUpdated", 
    "_OptionalDevicesAssistantPresenter__onEquipEntered", 
    "_OptionalDevicesAssistantPresenter__onVehicleChanged", 
    "_OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance", 
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_getEvents", 
    "_removeOptionalDevicesAssistantPanel", 
    "_wotPlusController", 
    "createToolTipContent", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance

- Kind: method
- Signature: (self, userHasSubscription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userHasSubscription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter"
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isObservingState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/presenters/comp7_light_optional_devices_assistant_presenter.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/optional_devices_assistant_presenter.py", 
    "first_line": 57, 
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

- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.Comp7LightOptionalDevicesAssistantPresenter — INHERITS → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onConfigModelUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onEquipEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._OptionalDevicesAssistantPresenter__validateWotPlusOptDeviseAssistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter.OptionalDevicesAssistantPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._Comp7LightOptionalDevicesObserver — INHERITS → gui.impl.lobby.hangar.presenters.optional_devices_assistant_presenter._OptionalDevicesObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver — DECLARES_METHOD → comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver.onExitState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter._OptionalDevicesObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter — IMPORTS → frameworks_common.state_machine.visitor (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_optional_devices_assistant_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:11Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 23 relationships.
