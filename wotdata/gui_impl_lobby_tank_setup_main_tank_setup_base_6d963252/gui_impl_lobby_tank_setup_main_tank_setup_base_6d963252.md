# gui.impl.lobby.tank_setup.main_tank_setup.base runtime API

- Module: gui.impl.lobby.tank_setup.main_tank_setup.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:51Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.main_tank_setup.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseSubModelView", 
    "MainTankSetupView", 
    "_logger", 
    "await_callback", 
    "logging", 
    "playSectionSelectSound", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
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

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView._doSwitch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.currentVehicleUpdated

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getCurrentSubView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSubView

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.resetVehicle

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.switch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.playSectionSelectSound

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.main_tank_setup.base.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.tank_setup.main_tank_setup.base.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView._doSwitch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.currentVehicleUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getCurrentSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.getSubView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.resetVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.setLocked (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.switch (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.main_tank_setup.base.MainTankSetupView — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.main_tank_setup.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.main_tank_setup.base — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:24:51Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 26 relationships.
