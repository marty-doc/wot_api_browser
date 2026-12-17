# gui.Scaleform.framework.entities.abstract.UtilsManagerMeta runtime API

- Module: gui.Scaleform.framework.entities.abstract.UtilsManagerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:16Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "UtilsManagerMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent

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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "changeStringCasing", 
    "getAbsoluteUrl", 
    "getCharFromVirtualKey", 
    "getFirstDayOfWeek", 
    "getGUINations", 
    "getHtmlIconText", 
    "getMonthsNames", 
    "getNationIndices", 
    "getNationNames", 
    "getWeekDayNames", 
    "intToStringWithPrefixPatern", 
    "isTwelveHoursFormat", 
    "mapScaleformToVirtualKey"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.changeStringCasing

- Kind: method
- Signature: (self, string, isUpper, properties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "string", 
      "isUpper", 
      "properties"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getAbsoluteUrl

- Kind: method
- Signature: (self, relativeUrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "relativeUrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getCharFromVirtualKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getFirstDayOfWeek

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getGUINations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getHtmlIconText

- Kind: method
- Signature: (self, properties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "properties"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getMonthsNames

- Kind: method
- Signature: (self, full, isUpper, isLower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "full", 
      "isUpper", 
      "isLower"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getNationIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getNationNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getWeekDayNames

- Kind: method
- Signature: (self, full, isUpper, isLower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "full", 
      "isUpper", 
      "isLower"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.intToStringWithPrefixPatern

- Kind: method
- Signature: (self, value, count, fill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "count", 
      "fill"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.isTwelveHoursFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.mapScaleformToVirtualKey

- Kind: method
- Signature: (self, inKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/UtilsManagerMeta.py", 
    "first_line": 27, 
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

- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getGUINations (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getNationIndices (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getNationNames (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:16Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.
