# gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:16Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Event", 
    "IMissionsContainerService", 
    "ISettingsCore", 
    "MissionsContainerService", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "collectUserMissionPlugins", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onHidePlugin", 
    "onShowPlugin", 
    "onSlideChanged", 
    "setPluginVisibility"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getSelectedSlide

- Kind: method
- Signature: (self, sliderId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sliderId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getVisiblePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.isPluginVisible

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSlide"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.setPluginVisibility

- Kind: method
- Signature: (self, viewAlias, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewAlias", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore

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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore", 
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

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_collectPlugins", 
    "_hidePlugin", 
    "_showPlugin", 
    "_updateVisiblePlugins", 
    "finalize", 
    "getSelectedSlide", 
    "getVisiblePlugins", 
    "isPluginVisible", 
    "onSlideChanged", 
    "setPluginVisibility", 
    "settingsCore"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._collectPlugins

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._hidePlugin

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._showPlugin

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._updateVisiblePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getSelectedSlide

- Kind: method
- Signature: (self, sliderId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sliderId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getVisiblePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.isPluginVisible

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSlide"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.setPluginVisibility

- Kind: method
- Signature: (self, viewAlias, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewAlias", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/missions_container_service.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.collectUserMissionPlugins

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.IMissionsContainerService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._collectPlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._hidePlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._showPlugin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService._updateVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getSelectedSlide (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.getVisiblePlugins (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.isPluginVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.onSlideChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService.setPluginVisibility (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service.MissionsContainerService — INHERITS → gui.impl.lobby.user_missions.hangar_widget.services.IMissionsContainerService (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.services.missions_container_service — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:16Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 45 relationships.
