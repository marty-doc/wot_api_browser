# gui.Scaleform.daapi.view.lobby.MinimapGrid runtime API

- Module: gui.Scaleform.daapi.view.lobby.MinimapGrid
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:16Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.MinimapGrid

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ISettingsCore", 
    "MinimapGrid", 
    "MinimapGridMeta", 
    "absolute_import", 
    "dependency", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCommand", 
    "as_addMessageS", 
    "as_setJoinedS", 
    "removeController", 
    "setActive", 
    "setClick", 
    "setController", 
    "setMapId", 
    "settingsCore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapGridMeta.MinimapGridMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.addCommand

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.as_addMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.as_setJoinedS

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.removeController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setClick

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setController

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setMapId

- Kind: method
- Signature: (self, mapId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/MinimapGrid.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_addPointS", 
    "as_clearPointsS", 
    "as_clickEnabledS", 
    "setClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_addPointS

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapGridMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_clearPointsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapGridMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_clickEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapGridMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.setClick

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MinimapGridMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_addPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_clearPointsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.as_clickEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta.setClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGridMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.addCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.as_addMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.as_setJoinedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.removeController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setController (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid.setMapId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.MinimapGrid.MinimapGrid — INHERITS → gui.Scaleform.daapi.view.meta.MinimapGridMeta.MinimapGridMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.MinimapGrid — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.MinimapGrid — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:16Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
