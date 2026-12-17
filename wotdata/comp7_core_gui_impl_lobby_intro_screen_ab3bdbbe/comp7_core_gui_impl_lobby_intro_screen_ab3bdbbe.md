# comp7_core.gui.impl.lobby.intro_screen runtime API

- Module: comp7_core.gui.impl.lobby.intro_screen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:36Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### comp7_core.gui.impl.lobby.intro_screen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "IGlobalListener", 
    "ISettingsCore", 
    "IntroScreen", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "absolute_import", 
    "comp7_core_model_helpers", 
    "createTooltipData", 
    "dependency", 
    "event_dispatcher", 
    "logging", 
    "typing"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore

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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore"
}

### comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ISettingsCore", 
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

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_IntroScreen__addListeners", 
    "_IntroScreen__onClose", 
    "_IntroScreen__onPollServerTime", 
    "_IntroScreen__onStatusUpdated", 
    "_IntroScreen__removeListeners", 
    "_IntroScreen__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_finalize", 
    "_modeController", 
    "_modelClazz", 
    "_onLoading", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz", 
    "createToolTip", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onStatusUpdated

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._calendarDayTooltipID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modeController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modelClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._onLoading

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonNameClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen._yearStateClazz

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/impl/lobby/intro_screen.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.IntroScreen.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.impl.lobby.intro_screen.ViewSettings"
}

### comp7_core.gui.impl.lobby.intro_screen._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_core.gui.impl.lobby.intro_screen.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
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

- comp7_core.gui.impl.lobby.intro_screen.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applySettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.applyStorages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.clearStorages (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.confirmChanges (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.fini (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getApplyMethod (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.getSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.init (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isSettingChanged (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.packSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.previewSetting (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.revertSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.interfaceScale (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.isReady (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.options (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.serverSettings (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ISettingsCore.storages (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__addListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onClose (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onPollServerTime (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__onStatusUpdated (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._IntroScreen__removeListeners (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._updateData (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.IntroScreen.onPrbEntitySwitched (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._modelClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.IntroScreen.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.IntroScreen — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewFlags — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewFlags.getViewType (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_METHOD → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.clear (Runtime class dictionary)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.flags (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.layoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.model (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.proxy (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — DECLARES_PROPERTY → comp7_core.gui.impl.lobby.intro_screen.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_core.gui.impl.lobby.intro_screen.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_core.gui.impl.lobby.intro_screen — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.impl.lobby.intro_screen — IMPORTS → comp7_core.gui.impl.lobby.comp7_core_helpers.comp7_core_model_helpers (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen — IMPORTS → logging (Runtime module namespace reference)
- comp7_core.gui.impl.lobby.intro_screen — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:36Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 83 relationships.
