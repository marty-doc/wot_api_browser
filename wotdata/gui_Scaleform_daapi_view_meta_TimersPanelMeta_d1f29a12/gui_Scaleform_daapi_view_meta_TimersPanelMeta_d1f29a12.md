# gui.Scaleform.daapi.view.meta.TimersPanelMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TimersPanelMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:21Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TimersPanelMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseDAAPIComponent", 
    "TimersPanelMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent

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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent

- Kind: method
- Signature: (self, event, componentPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent

- Kind: method
- Signature: (self, alias, viewPy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._disposeWithReloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.components

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.componentsSnapshot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent"
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.reloadComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.setAlias

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent", 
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

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "as_hideS", 
    "as_hideSecondaryTimerS", 
    "as_setInitDataS", 
    "as_setSecondaryTimeSnapshotS", 
    "as_setSecondaryTimerTextS", 
    "as_setSpeedS", 
    "as_setTimeInSecondsS", 
    "as_setTimeSnapshotS", 
    "as_setTimerTextS", 
    "as_setVerticalOffsetS", 
    "as_showS", 
    "as_showSecondaryTimerS", 
    "as_turnOnStackViewS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_hideS

- Kind: method
- Signature: (self, timerTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timerTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_hideSecondaryTimerS

- Kind: method
- Signature: (self, secTimerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "secTimerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSecondaryTimeSnapshotS

- Kind: method
- Signature: (self, secTimerID, totalSeconds, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "totalSeconds", 
      "currentTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSecondaryTimerTextS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "title", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSpeedS

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimeInSecondsS

- Kind: method
- Signature: (self, timerTypeID, totalSeconds, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "totalSeconds", 
      "currentTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimeSnapshotS

- Kind: method
- Signature: (self, timerTypeID, totalSeconds, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "totalSeconds", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimerTextS

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerID", 
      "title", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setVerticalOffsetS

- Kind: method
- Signature: (self, offsetY)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offsetY"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_showS

- Kind: method
- Signature: (self, timerTypeID, timerViewTypeID, isBubble)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "timerTypeID", 
      "timerViewTypeID", 
      "isBubble"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_showSecondaryTimerS

- Kind: method
- Signature: (self, secTimerID, totalSeconds, currentTime, secondInRow, isRestored)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "secTimerID", 
      "totalSeconds", 
      "currentTime", 
      "secondInRow", 
      "isRestored"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_turnOnStackViewS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TimersPanelMeta.py", 
    "first_line": 49, 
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

- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__destroyPythonComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__fireRegisteringEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._BaseDAAPIComponent__unregisterPythonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._disposeWithReloading (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent._onUnregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.isFlashComponentRegistered (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.registerFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.reloadComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.setAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.unregisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.components (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent.componentsSnapshot (Runtime property descriptor)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.BaseDAAPIComponent — INHERITS → gui.Scaleform.framework.entities.abstract.BaseDAAPIComponentMeta.BaseDAAPIComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_hideSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSecondaryTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSecondaryTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setSpeedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimeInSecondsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimeSnapshotS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setTimerTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_setVerticalOffsetS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_showSecondaryTimerS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta.as_turnOnStackViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TimersPanelMeta.TimersPanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:21Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 34 relationships.
