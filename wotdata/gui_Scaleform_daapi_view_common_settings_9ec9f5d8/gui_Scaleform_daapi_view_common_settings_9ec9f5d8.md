# gui.Scaleform.daapi.view.common.settings runtime API

- Module: gui.Scaleform.daapi.view.common.settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:39Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SettingsParams", 
    "SettingsWindow", 
    "absolute_import", 
    "acoustic_popover", 
    "acoustic_presets", 
    "color_settings_view", 
    "gamma_wizard", 
    "mixins"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_SettingsWindow__apply", 
    "_SettingsWindow__applyLimitedUISetting", 
    "_SettingsWindow__commitSettings", 
    "_SettingsWindow__getSettings", 
    "_SettingsWindow__getSettingsParam", 
    "_SettingsWindow__isGraphicsPresetApplied", 
    "_SettingsWindow__onServerSettingChanged", 
    "_SettingsWindow__onSettingsChanged", 
    "_SettingsWindow__refreshSettings", 
    "_SettingsWindow__restartGame", 
    "_SettingsWindow__setColorGradingTechnique", 
    "_SettingsWindow__setLimitedUISettingVisibility", 
    "_SettingsWindow__setPhysicsSoundVisibility", 
    "_SettingsWindow__updateInterfaceScale", 
    "_SettingsWindow__updateNewSettingsCounters", 
    "_applySettings", 
    "_dispose", 
    "_populate", 
    "_update", 
    "altBulbPreview", 
    "altVoicesPreview", 
    "anonymizerController", 
    "applySettings", 
    "artyBulbPreview", 
    "autodetectAcousticType", 
    "autodetectPhysicsSoundQuality", 
    "autodetectQuality", 
    "bwProto", 
    "canSelectAcousticType", 
    "canSelectPhysicsSoundQuality", 
    "isSoundModeValid", 
    "limitedUIController", 
    "lobbyContext", 
    "onCounterTargetVisited", 
    "onRecreateDevice", 
    "onSettingsChange", 
    "onTabSelected", 
    "onWindowClose", 
    "openColorSettings", 
    "openGammaWizard", 
    "restartNewbieBattleHints", 
    "settingsCore", 
    "showWarningDialog", 
    "startVOIPTest", 
    "stopAltBulbPreview", 
    "stopArtyBulbPreview", 
    "stopVoicesPreview", 
    "updateCaptureDevices"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__apply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settings", 
      "restartApproved", 
      "isCloseWnd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__applyLimitedUISetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__commitSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "settings", 
      "restartApproved", 
      "isCloseWnd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__getSettingsParam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__isGraphicsPresetApplied

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__refreshSettings

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__restartGame

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setColorGradingTechnique

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__updateInterfaceScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__updateNewSettingsCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._applySettings

- Kind: method
- Signature: (self, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settings", 
      "isCloseWnd"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.altBulbPreview

- Kind: method
- Signature: (self, sampleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sampleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.altVoicesPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.applySettings

- Kind: method
- Signature: (self, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settings", 
      "isCloseWnd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.artyBulbPreview

- Kind: method
- Signature: (self, sampleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sampleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectAcousticType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectPhysicsSoundQuality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectQuality

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.canSelectAcousticType

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.canSelectPhysicsSoundQuality

- Kind: method
- Signature: (self, optionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionIdx"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.isSoundModeValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.onCounterTargetVisited

- Kind: method
- Signature: (self, tabName, subTabName, controlsIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tabName", 
      "subTabName", 
      "controlsIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.onSettingsChange

- Kind: method
- Signature: (self, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.onTabSelected

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.openColorSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.openGammaWizard

- Kind: method
- Signature: (self, x, y, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.restartNewbieBattleHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.showWarningDialog

- Kind: method
- Signature: (self, dialogID, settings, isCloseWnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dialogID", 
      "settings", 
      "isCloseWnd"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.startVOIPTest

- Kind: method
- Signature: (self, isVoiceTestStarted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVoiceTestStarted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopAltBulbPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopArtyBulbPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopVoicesPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/SettingsWindow.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.SettingsWindow.updateCaptureDevices

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.SettingsWindow", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__applyLimitedUISetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__commitSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__getSettingsParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__isGraphicsPresetApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__refreshSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__restartGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setColorGradingTechnique (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setLimitedUISettingVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__setPhysicsSoundVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__updateInterfaceScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._SettingsWindow__updateNewSettingsCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.altBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.altVoicesPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.artyBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.autodetectQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.canSelectAcousticType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.canSelectPhysicsSoundQuality (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.isSoundModeValid (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.onCounterTargetVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.onRecreateDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.onSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.openColorSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.openGammaWizard (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.restartNewbieBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.showWarningDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.startVOIPTest (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopAltBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopArtyBulbPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.stopVoicesPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.SettingsWindow.updateCaptureDevices (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.SettingsWindow — INHERITS → gui.Scaleform.daapi.view.meta.SettingsWindowMeta.SettingsWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.SettingsParams (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.acoustic_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.acoustic_presets (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.color_settings_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.gamma_wizard (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings — IMPORTS → gui.Scaleform.daapi.view.common.settings.mixins (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:39Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 50 relationships.
