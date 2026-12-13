# account_helpers.gameplay_ctx runtime API

- Module: account_helpers.gameplay_ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:06Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### account_helpers.gameplay_ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ArenaType", 
    "ENABLED_ARENA_EPIC_NAMES", 
    "ENABLED_ARENA_GAMEPLAY_NAMES", 
    "ISettingsCore", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_ASSAULT2_GP_NAME", 
    "_setMask", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "getDefaultMask", 
    "getMask", 
    "isCreationEnabled", 
    "setMaskByNames"
  ]
}

### account_helpers.gameplay_ctx.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### account_helpers.gameplay_ctx.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.gameplay_ctx.ISettingsCore"
}

### account_helpers.gameplay_ctx.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx._ASSAULT2_GP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.gameplay_ctx._setMask

- Kind: function
- Signature: (gameplayMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.getDefaultMask

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.getMask

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.isCreationEnabled

- Kind: function
- Signature: (gameplayName, isEpic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.gameplay_ctx.setMaskByNames

- Kind: function
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.applySetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.applySettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.applyStorages (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.clear (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.clearStorages (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.confirmChanges (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.fini (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.getApplyMethod (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.getSetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.init (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.isSettingChanged (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.packSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.previewSetting (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.revertSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_METHOD → account_helpers.gameplay_ctx.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_PROPERTY → account_helpers.gameplay_ctx.ISettingsCore.interfaceScale (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_PROPERTY → account_helpers.gameplay_ctx.ISettingsCore.isReady (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_PROPERTY → account_helpers.gameplay_ctx.ISettingsCore.options (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_PROPERTY → account_helpers.gameplay_ctx.ISettingsCore.serverSettings (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore — DECLARES_PROPERTY → account_helpers.gameplay_ctx.ISettingsCore.storages (Runtime property descriptor)
- account_helpers.gameplay_ctx.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.gameplay_ctx — IMPORTS → ArenaType (Runtime module namespace reference)
- account_helpers.gameplay_ctx — IMPORTS → constants (Runtime module namespace reference)
- account_helpers.gameplay_ctx — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:06Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 25 relationships.
