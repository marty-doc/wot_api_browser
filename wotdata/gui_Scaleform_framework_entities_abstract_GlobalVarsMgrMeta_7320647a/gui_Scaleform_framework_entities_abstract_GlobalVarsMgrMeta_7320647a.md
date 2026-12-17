# gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta runtime API

- Module: gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:07Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "GlobalVarsMgrMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_BaseDAAPIComponent__destroyPythonComponents", 
    "_BaseDAAPIComponent__fireRegisteringEvent", 
    "_BaseDAAPIComponent__unregisterPythonComponent", 
    "_dispose", 
    "_disposeWithReloading", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_onUnregisterFlashComponent", 
    "components", 
    "componentsSnapshot", 
    "getActive", 
    "getAlias", 
    "getComponent", 
    "guiLoader", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "reloadComponents", 
    "setActive", 
    "setAlias", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pyReloading"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "componentPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "viewPy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/BaseDAAPIComponent.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getLocaleOverride", 
    "isAsia", 
    "isChina", 
    "isDevelopment", 
    "isFortificationAvailable", 
    "isFreeXpToTankman", 
    "isInRoaming", 
    "isKorea", 
    "isLoginLoadedAtFirstTime", 
    "isPersonalMissionsEnabled", 
    "isRentalsEnabled", 
    "isRoamingEnabled", 
    "isShowLangaugeBar", 
    "isShowServerStats", 
    "isTradeInEnabled", 
    "isTutorialRunning", 
    "isVehicleRestoreEnabled"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.getLocaleOverride

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isAsia

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isChina

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isDevelopment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isFortificationAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isFreeXpToTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isInRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isKorea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isLoginLoadedAtFirstTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isPersonalMissionsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isRentalsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isRoamingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isShowLangaugeBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isShowServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isTradeInEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isTutorialRunning

- Kind: method
- Signature: (self, tutorialID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tutorialID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isVehicleRestoreEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/GlobalVarsMgrMeta.py", 
    "first_line": 71, 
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

- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.getLocaleOverride (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isAsia (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isChina (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isDevelopment (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isFortificationAvailable (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isFreeXpToTankman (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isInRoaming (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isKorea (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isLoginLoadedAtFirstTime (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isRentalsEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isRoamingEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isShowLangaugeBar (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isShowServerStats (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isTradeInEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isTutorialRunning (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.GlobalVarsMgrMeta.GlobalVarsMgrMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:07Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 38 relationships.
