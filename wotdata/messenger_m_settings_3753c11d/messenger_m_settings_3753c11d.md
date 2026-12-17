# messenger.m_settings runtime API

- Module: messenger.m_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:15Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### messenger.m_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLE_CHANNEL", 
    "Event", 
    "ISettingsCore", 
    "LOG_ERROR", 
    "MessageTemplates", 
    "MessengerSettings", 
    "XMLCollection", 
    "_BattleMessageLifeCycle", 
    "_BattleSettings", 
    "_ColorScheme", 
    "_LobbySettings", 
    "_ServiceChannelSettings", 
    "_UserPrefs", 
    "_getAccountRepository", 
    "_makeDefUserPrefs", 
    "absolute_import", 
    "defaultdict", 
    "dependency", 
    "doc_loaders", 
    "namedtuple", 
    "viewitems", 
    "viewvalues"
  ]
}

### messenger.m_settings.BATTLE_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.m_settings.BATTLE_CHANNEL.isInitialized

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.BATTLE_CHANNEL", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.ISettingsCore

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

### messenger.m_settings.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

### messenger.m_settings.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

### messenger.m_settings.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

### messenger.m_settings.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

### messenger.m_settings.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings.ISettingsCore"
}

### messenger.m_settings.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.ISettingsCore", 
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

### messenger.m_settings.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.m_settings.MessageTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_make", 
    "_makeBgIconsData", 
    "_makeButtonData", 
    "format", 
    "groupID", 
    "lifeTime", 
    "priority"
  ], 
  "bases": [
    "helpers.html.templates.XMLCollection"
  ]
}

### messenger.m_settings.MessageTemplates._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessageTemplates._makeBgIconsData

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessageTemplates._makeButtonData

- Kind: method
- Signature: (self, sourceID, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sourceID", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessageTemplates.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.m_settings.MessageTemplates.groupID

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessageTemplates.lifeTime

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessageTemplates.priority

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessageTemplates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/doc_loaders/html_templates.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_MessengerSettings__accs_onSettingsChanged", 
    "_MessengerSettings__colorsSchemes", 
    "_MessengerSettings__defaultUserPrefsSnapshot", 
    "_MessengerSettings__eManager", 
    "_MessengerSettings__isUserPrefsInited", 
    "_MessengerSettings__messageFormatters", 
    "battle", 
    "fini", 
    "getColorScheme", 
    "htmlTemplates", 
    "init", 
    "lobby", 
    "msgTemplates", 
    "onColorsSchemesUpdated", 
    "onUserPreferencesUpdated", 
    "resetBattleReceiverIfNeed", 
    "resetUserPreferences", 
    "saveUserPreferences", 
    "server", 
    "settingsCore", 
    "update", 
    "userPrefs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.m_settings.MessengerSettings._MessengerSettings__accs_onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.getColorScheme

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.resetBattleReceiverIfNeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.resetUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.saveUserPreferences

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.MessengerSettings.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.MessengerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.XMLCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_make", 
    "load"
  ], 
  "bases": [
    "helpers.html.templates.Collection"
  ]
}

### messenger.m_settings.XMLCollection._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.XMLCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/html/templates.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.XMLCollection.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings.XMLCollection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "clear"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/helpers/html/templates.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._BattleMessageLifeCycle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_MessageInBattle(lifeTime, alphaSpeed)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alphaSpeed", 
    "lifeTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.m_settings._BattleMessageLifeCycle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._BattleMessageLifeCycle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _MessageInBattle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._BattleMessageLifeCycle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _MessageInBattle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.m_settings._BattleMessageLifeCycle.alphaSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

### messenger.m_settings._BattleMessageLifeCycle.lifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._BattleMessageLifeCycle"
}

### messenger.m_settings._BattleSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "alphaForLastMessages", 
    "battleRoyaleTooltip", 
    "chatIsLockedCountryControlToolTipText", 
    "chatIsLockedOtherControlToolTipText", 
    "chatIsLockedParentalControlToolTipText", 
    "chatIsLockedToolTipText", 
    "hintText", 
    "inactiveStateAlpha", 
    "lastReceiver", 
    "lifeTimeRecoveredMessages", 
    "messageFormat", 
    "messageLifeCycle", 
    "numberOfMessagesInHistory", 
    "receivers", 
    "recoveredLatestMessages", 
    "targetFormat", 
    "toolTipText", 
    "toolTipTextWithMuteInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.m_settings._ColorScheme

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getColor", 
    "getColors", 
    "getColorsNames", 
    "getDefColorName", 
    "getHexStr", 
    "iterColors", 
    "iterHexs", 
    "setCurrent"
  ], 
  "bases": [
    "collections.defaultdict"
  ]
}

### messenger.m_settings._ColorScheme.getColor

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.getColors

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.getColorsNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.getDefColorName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.getHexStr

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.iterColors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.iterHexs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ColorScheme.setCurrent

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ColorScheme", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._LobbySettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LobbySettings__messageFormats", 
    "badWordFormat", 
    "getMessageFormat", 
    "messageRawFormat", 
    "onSettingsLoaded", 
    "serviceChannel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.m_settings._LobbySettings.getMessageFormat

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._LobbySettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._LobbySettings.onSettingsLoaded

- Kind: method
- Signature: (self, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._LobbySettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ServiceChannelSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ServiceChannelSettings(highPriorityMsgLifeTime, highPriorityMsgAlphaSpeed, mediumPriorityMsgLifeTime, mediumPriorityMsgAlphaSpeed, stackLength, padding)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "highPriorityMsgAlphaSpeed", 
    "highPriorityMsgLifeTime", 
    "mediumPriorityMsgAlphaSpeed", 
    "mediumPriorityMsgLifeTime", 
    "padding", 
    "stackLength"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.m_settings._ServiceChannelSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ServiceChannelSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ServiceChannelSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ServiceChannelSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ServiceChannelSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._ServiceChannelSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ServiceChannelSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.m_settings._ServiceChannelSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.m_settings._ServiceChannelSettings.highPriorityMsgAlphaSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._ServiceChannelSettings.highPriorityMsgLifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgAlphaSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgLifeTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._ServiceChannelSettings.padding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._ServiceChannelSettings.stackLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._ServiceChannelSettings"
}

### messenger.m_settings._UserPrefs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_UserPrefs(version, datetimeIdx, enableOlFilter, enableSpamFilter, invitesFromFriendsOnly, storeReceiverInBattle, disableBattleChat, chatContactsListOnly, receiveFriendshipRequest, receiveInvitesInBattle)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chatContactsListOnly", 
    "datetimeIdx", 
    "disableBattleChat", 
    "enableOlFilter", 
    "enableSpamFilter", 
    "invitesFromFriendsOnly", 
    "receiveFriendshipRequest", 
    "receiveInvitesInBattle", 
    "storeReceiverInBattle", 
    "version"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.m_settings._UserPrefs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.m_settings._UserPrefs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._UserPrefs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _UserPrefs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.m_settings._UserPrefs", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._UserPrefs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _UserPrefs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.m_settings._UserPrefs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### messenger.m_settings._UserPrefs.chatContactsListOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.datetimeIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.disableBattleChat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.enableOlFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.enableSpamFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.invitesFromFriendsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.receiveFriendshipRequest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.receiveInvitesInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.storeReceiverInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._UserPrefs.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.m_settings._UserPrefs"
}

### messenger.m_settings._getAccountRepository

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
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings._makeDefUserPrefs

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
    "filename": "scripts/client/messenger/m_settings.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.m_settings.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### messenger.m_settings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### messenger.m_settings.viewitems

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

### messenger.m_settings.viewvalues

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

- messenger.m_settings.BATTLE_CHANNEL — DECLARES_METHOD → messenger.m_settings.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.m_settings.BATTLE_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.applySetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.applySettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.applyStorages (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.clear (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.clearStorages (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.confirmChanges (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.fini (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.getApplyMethod (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.getSetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.init (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.isSettingChanged (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.packSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.previewSetting (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.revertSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_METHOD → messenger.m_settings.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- messenger.m_settings.ISettingsCore — DECLARES_PROPERTY → messenger.m_settings.ISettingsCore.interfaceScale (Runtime property descriptor)
- messenger.m_settings.ISettingsCore — DECLARES_PROPERTY → messenger.m_settings.ISettingsCore.isReady (Runtime property descriptor)
- messenger.m_settings.ISettingsCore — DECLARES_PROPERTY → messenger.m_settings.ISettingsCore.options (Runtime property descriptor)
- messenger.m_settings.ISettingsCore — DECLARES_PROPERTY → messenger.m_settings.ISettingsCore.serverSettings (Runtime property descriptor)
- messenger.m_settings.ISettingsCore — DECLARES_PROPERTY → messenger.m_settings.ISettingsCore.storages (Runtime property descriptor)
- messenger.m_settings.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates._make (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates._makeBgIconsData (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates._makeButtonData (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates.format (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates.groupID (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates.lifeTime (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — DECLARES_METHOD → messenger.m_settings.MessageTemplates.priority (Runtime class dictionary)
- messenger.m_settings.MessageTemplates — INHERITS → helpers.html.templates.XMLCollection (Runtime class __bases__)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings._MessengerSettings__accs_onSettingsChanged (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.fini (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.getColorScheme (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.init (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.resetBattleReceiverIfNeed (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.resetUserPreferences (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.saveUserPreferences (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — DECLARES_METHOD → messenger.m_settings.MessengerSettings.update (Runtime class dictionary)
- messenger.m_settings.MessengerSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.m_settings.XMLCollection — DECLARES_METHOD → messenger.m_settings.XMLCollection._make (Runtime class dictionary)
- messenger.m_settings.XMLCollection — DECLARES_METHOD → messenger.m_settings.XMLCollection.load (Runtime class dictionary)
- messenger.m_settings.XMLCollection — INHERITS → helpers.html.templates.Collection (Runtime class __bases__)
- messenger.m_settings._BattleMessageLifeCycle — DECLARES_METHOD → messenger.m_settings._BattleMessageLifeCycle._asdict (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle — DECLARES_METHOD → messenger.m_settings._BattleMessageLifeCycle._make (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle — DECLARES_METHOD → messenger.m_settings._BattleMessageLifeCycle._replace (Runtime class dictionary)
- messenger.m_settings._BattleMessageLifeCycle — DECLARES_PROPERTY → messenger.m_settings._BattleMessageLifeCycle.alphaSpeed (Runtime property descriptor)
- messenger.m_settings._BattleMessageLifeCycle — DECLARES_PROPERTY → messenger.m_settings._BattleMessageLifeCycle.lifeTime (Runtime property descriptor)
- messenger.m_settings._BattleMessageLifeCycle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings._BattleSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.getColor (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.getColors (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.getColorsNames (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.getDefColorName (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.getHexStr (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.iterColors (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.iterHexs (Runtime class dictionary)
- messenger.m_settings._ColorScheme — DECLARES_METHOD → messenger.m_settings._ColorScheme.setCurrent (Runtime class dictionary)
- messenger.m_settings._ColorScheme — INHERITS → collections.defaultdict (Runtime class __bases__)
- messenger.m_settings._LobbySettings — DECLARES_METHOD → messenger.m_settings._LobbySettings.getMessageFormat (Runtime class dictionary)
- messenger.m_settings._LobbySettings — DECLARES_METHOD → messenger.m_settings._LobbySettings.onSettingsLoaded (Runtime class dictionary)
- messenger.m_settings._LobbySettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.m_settings._ServiceChannelSettings — DECLARES_METHOD → messenger.m_settings._ServiceChannelSettings._asdict (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings — DECLARES_METHOD → messenger.m_settings._ServiceChannelSettings._make (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings — DECLARES_METHOD → messenger.m_settings._ServiceChannelSettings._replace (Runtime class dictionary)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.highPriorityMsgAlphaSpeed (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.highPriorityMsgLifeTime (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgAlphaSpeed (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.mediumPriorityMsgLifeTime (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.padding (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — DECLARES_PROPERTY → messenger.m_settings._ServiceChannelSettings.stackLength (Runtime property descriptor)
- messenger.m_settings._ServiceChannelSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings._UserPrefs — DECLARES_METHOD → messenger.m_settings._UserPrefs._asdict (Runtime class dictionary)
- messenger.m_settings._UserPrefs — DECLARES_METHOD → messenger.m_settings._UserPrefs._make (Runtime class dictionary)
- messenger.m_settings._UserPrefs — DECLARES_METHOD → messenger.m_settings._UserPrefs._replace (Runtime class dictionary)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.chatContactsListOnly (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.datetimeIdx (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.disableBattleChat (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.enableOlFilter (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.enableSpamFilter (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.invitesFromFriendsOnly (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.receiveFriendshipRequest (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.receiveInvitesInBattle (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.storeReceiverInBattle (Runtime property descriptor)
- messenger.m_settings._UserPrefs — DECLARES_PROPERTY → messenger.m_settings._UserPrefs.version (Runtime property descriptor)
- messenger.m_settings._UserPrefs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.m_settings.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- messenger.m_settings — IMPORTS → Event (Runtime module namespace reference)
- messenger.m_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.m_settings — IMPORTS → messenger.doc_loaders (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:15Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 91 relationships.
