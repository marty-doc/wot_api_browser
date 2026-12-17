# frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:03Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "FrontlineRespawnViewMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent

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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent", 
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

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "as_handleAsReplayS", 
    "as_resetRespawnStateS", 
    "as_setLaneStateS", 
    "as_setMapDimensionsS", 
    "as_setRespawnLocationsS", 
    "as_setSelectedLocationS", 
    "as_updateAutoTimerS", 
    "as_updateTimerS", 
    "onDeploymentReady", 
    "onLocationSelected", 
    "onRespawnBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_handleAsReplayS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_resetRespawnStateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setLaneStateS

- Kind: method
- Signature: (self, laneId, value, blockReasonText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "laneId", 
      "value", 
      "blockReasonText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, mapWidth, mapHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapWidth", 
      "mapHeight"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setRespawnLocationsS

- Kind: method
- Signature: (self, locations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locations"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setSelectedLocationS

- Kind: method
- Signature: (self, pointIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_updateAutoTimerS

- Kind: method
- Signature: (self, timeIsOver, mainTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeIsOver", 
      "mainTimer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_updateTimerS

- Kind: method
- Signature: (self, timeIsOver, mainTimer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeIsOver", 
      "mainTimer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onDeploymentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onLocationSelected

- Kind: method
- Signature: (self, pointIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onRespawnBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineRespawnViewMeta.py", 
    "first_line": 15, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_handleAsReplayS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_resetRespawnStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setLaneStateS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setMapDimensionsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setRespawnLocationsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_setSelectedLocationS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_updateAutoTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.as_updateTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onDeploymentReady (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onLocationSelected (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta.onRespawnBtnClick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineRespawnViewMeta.FrontlineRespawnViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:03Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
