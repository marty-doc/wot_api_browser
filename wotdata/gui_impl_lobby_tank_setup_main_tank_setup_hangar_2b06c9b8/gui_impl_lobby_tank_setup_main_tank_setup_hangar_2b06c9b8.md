# gui.impl.lobby.tank_setup.main_tank_setup.hangar runtime API

- Module: gui.impl.lobby.tank_setup.main_tank_setup.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:45Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.main_tank_setup.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AsyncReturn", 
    "HangarMainTankSetupView", 
    "MainTankSetupView", 
    "showIntro", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_doSwitch", 
    "currentInteractor"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView._doSwitch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView", 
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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView.currentInteractor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_MainTankSetupView__isLocked", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_builder", 
    "_doSwitch", 
    "_subViews", 
    "canQuit", 
    "currentVehicleUpdated", 
    "finalize", 
    "getCurrentSubView", 
    "getSelectedSetup", 
    "getSubView", 
    "initialize", 
    "onLoading", 
    "resetVehicle", 
    "setLocked", 
    "switch", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView._doSwitch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.currentVehicleUpdated

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getCurrentSubView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSubView

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "selectedSection", 
      "selectedSlot"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.resetVehicle

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactingItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.switch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/main_tank_setup/base.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.showIntro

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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.impl.lobby.tank_setup.main_tank_setup.hangar.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView.currentInteractor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView — INHERITS → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.currentVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getCurrentSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.resetVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.setLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.switch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:45Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 18 relationships.
