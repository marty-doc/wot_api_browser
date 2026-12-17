# messenger.gui.Scaleform.meta.ChannelComponentMeta runtime API

- Module: messenger.gui.Scaleform.meta.ChannelComponentMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:47Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.ChannelComponentMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "ChannelComponentMeta"
  ]
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent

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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent"
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent"
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent", 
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

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_addMessageS", 
    "as_getLastUnsentMessageS", 
    "as_notifyInfoChangedS", 
    "as_setJoinedS", 
    "as_setLastUnsentMessageS", 
    "getHistory", 
    "getMessageMaxLength", 
    "isJoined", 
    "onLinkClick", 
    "sendMessage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_addMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_getLastUnsentMessageS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_notifyInfoChangedS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_setJoinedS

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_setLastUnsentMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.getHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.getMessageMaxLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.isJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.onLinkClick

- Kind: method
- Signature: (self, linkCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "linkCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.sendMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/ChannelComponentMeta.py", 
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

- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_PROPERTY → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — DECLARES_PROPERTY → messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_addMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_getLastUnsentMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_notifyInfoChangedS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_setJoinedS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.as_setLastUnsentMessageS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.getMessageMaxLength (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.onLinkClick (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.meta.ChannelComponentMeta.ChannelComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:47Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
