# gui.hangar_cameras.hangar_camera_settings_listener runtime API

- Module: gui.hangar_cameras.hangar_camera_settings_listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:40Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.hangar_cameras.hangar_camera_settings_listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BoundMethodWeakref", 
    "HangarCameraSettingsListener", 
    "HangarSpaceListener", 
    "ISettingsCore", 
    "dependency"
  ]
}

### gui.hangar_cameras.hangar_camera_settings_listener.BoundMethodWeakref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HangarCameraSettingsListener__onSettingsChanged", 
    "_activate", 
    "_deactivate", 
    "destroy", 
    "registerSettingHandler", 
    "settingsCore", 
    "unregisterSettingsHandler"
  ], 
  "bases": [
    "gui.hangar_cameras.hangar_space_listener.HangarSpaceListener"
  ]
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._deactivate

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.registerSettingHandler

- Kind: method
- Signature: (self, setting, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setting", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.unregisterSettingsHandler

- Kind: method
- Signature: (self, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setting"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_camera_settings_listener.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_activate", 
    "_deactivate", 
    "destroy", 
    "hangarSpace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._deactivate

- Kind: method
- Signature: (self, inited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inited"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_cameras/hangar_space_listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore"
}

### gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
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

- gui.hangar_cameras.hangar_camera_settings_listener.BoundMethodWeakref — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._HangarCameraSettingsListener__onSettingsChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.registerSettingHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener.unregisterSettingsHandler (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarCameraSettingsListener — INHERITS → gui.hangar_cameras.hangar_space_listener.HangarSpaceListener (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._activate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener._deactivate (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener.destroy (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.HangarSpaceListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applySettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clear (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.fini (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.getSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.init (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.packSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_METHOD → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.isReady (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.options (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — DECLARES_PROPERTY → gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore.storages (Runtime property descriptor)
- gui.hangar_cameras.hangar_camera_settings_listener.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_cameras.hangar_camera_settings_listener — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:40Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 35 relationships.
