# gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta runtime API

- Module: gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:17Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "VoiceChatManagerMeta"
  ]
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent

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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent"
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_onPlayerSpeakS", 
    "isPlayerSpeaking", 
    "isVOIPAvailable", 
    "isVOIPEnabled", 
    "isVivox"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.as_onPlayerSpeakS

- Kind: method
- Signature: (self, accountDBID, isSpeak, isHimseljoinUnitButtonf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "isSpeak", 
      "isHimseljoinUnitButtonf"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/VoiceChatManagerMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/VoiceChatManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVOIPAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/VoiceChatManagerMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/VoiceChatManagerMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVivox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/VoiceChatManagerMeta.py", 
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

- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.as_onPlayerSpeakS (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isPlayerSpeaking (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVOIPAvailable (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVOIPEnabled (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta.isVivox (Runtime class dictionary)
- gui.Scaleform.framework.entities.abstract.VoiceChatManagerMeta.VoiceChatManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:17Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
