# gui.impl.lobby.tank_setup.main_tank_setup.hangar runtime API

- Module: gui.impl.lobby.tank_setup.main_tank_setup.hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:51Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.main_tank_setup.hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 5, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.HangarMainTankSetupView"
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

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView._doSwitch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.currentVehicleUpdated

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getCurrentSubView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.getSubView

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.resetVehicle

- Kind: method
- Signature: (self, interactingItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.setLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.switch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.main_tank_setup.hangar.MainTankSetupView"
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.showIntro

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.tank_setup.main_tank_setup.hangar.wg_async

- Kind: function
- Signature: (func)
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

- 2026-12-13T12:24:51Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 18 relationships.
