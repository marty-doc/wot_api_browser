# gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:21Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AmmunitionSetupViewAdaptor", 
    "HangarAmmunitionSetupView", 
    "IHangarGuiController", 
    "InjectComponentAdaptor", 
    "absolute_import", 
    "collectAmmunitionSetupView", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_AmmunitionSetupViewAdaptor__hangarGuiCtrl", 
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/ammunition_setup_view_adaptor.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_HangarAmmunitionSetupView__getTankSetupBuilder", 
    "_HangarAmmunitionSetupView__onWotPlusDataChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_finalize", 
    "_initialize", 
    "_wotPlusController"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged

- Kind: method
- Signature: (self, isEnabledVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabledVal"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/hangar.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.collectAmmunitionSetupView

- Kind: function
- Signature: (viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 846, 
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

- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.AmmunitionSetupViewAdaptor — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__getTankSetupBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._HangarAmmunitionSetupView__onWotPlusDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — INHERITS → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.HangarAmmunitionSetupView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.ammunition_setup_view_adaptor — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:21Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
