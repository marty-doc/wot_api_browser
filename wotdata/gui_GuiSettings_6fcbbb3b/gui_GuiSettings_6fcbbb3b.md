# gui.GuiSettings runtime API

- Module: gui.GuiSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:04Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.GuiSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BrowserProps", 
    "EULAProps", 
    "EasterEggProps", 
    "GUI_SETTINGS_FILE_PATH", 
    "GuiSettings", 
    "LoginRssFeedProps", 
    "PostBattleExchangeProps", 
    "SoftException", 
    "VIDEO_SETTINGS_FILE_PATH", 
    "_DEFAULT_SETTINGS", 
    "_MacrosValue", 
    "_SETTING_CONVERTERS", 
    "_convertEULASetting", 
    "_convertToNamedTuple", 
    "_convertVector4ToTuple", 
    "_logger", 
    "_readItemMacros", 
    "_readMacros", 
    "absolute_import", 
    "constants", 
    "getClientLanguage", 
    "logging", 
    "macroses", 
    "namedtuple", 
    "nations", 
    "resource_helper", 
    "time_utils", 
    "viewitems"
  ]
}

### gui.GuiSettings.BrowserProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BrowserProps(url, params)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "params", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.GuiSettings.BrowserProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.BrowserProps"
}

### gui.GuiSettings.BrowserProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BrowserProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.BrowserProps"
}

### gui.GuiSettings.BrowserProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BrowserProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.BrowserProps"
}

### gui.GuiSettings.BrowserProps.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.BrowserProps"
}

### gui.GuiSettings.BrowserProps.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.BrowserProps"
}

### gui.GuiSettings.EULAProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EULAProps__full", 
    "_EULAProps__url", 
    "full", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.GuiSettings.EULAProps.full

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.EULAProps"
}

### gui.GuiSettings.EULAProps.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.EULAProps"
}

### gui.GuiSettings.EasterEggProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EasterEggProps(enabled, ruLangGroup)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "ruLangGroup"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.GuiSettings.EasterEggProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.EasterEggProps"
}

### gui.GuiSettings.EasterEggProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EasterEggProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.EasterEggProps"
}

### gui.GuiSettings.EasterEggProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EasterEggProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.EasterEggProps"
}

### gui.GuiSettings.EasterEggProps.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.EasterEggProps"
}

### gui.GuiSettings.EasterEggProps.ruLangGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.EasterEggProps"
}

### gui.GuiSettings.GUI_SETTINGS_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.GuiSettings.GuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_GuiSettings__applyMacros", 
    "_GuiSettings__checkAndReplaceMacros", 
    "checkAndReplaceWebBridgeMacros", 
    "checkAndReplaceWebShopMacros", 
    "isEmpty", 
    "isGuiEnabled", 
    "isShowLanguageBar", 
    "lookup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.GuiSettings.GuiSettings._GuiSettings__applyMacros

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings._GuiSettings__checkAndReplaceMacros

- Kind: method
- Signature: (self, rootUrlName, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.checkAndReplaceWebBridgeMacros

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.checkAndReplaceWebShopMacros

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.isEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.isGuiEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.isShowLanguageBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.GuiSettings.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.GuiSettings"
}

### gui.GuiSettings.LoginRssFeedProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LoginRssFeedProps(show, url, internalBrowser)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "internalBrowser", 
    "show", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.GuiSettings.LoginRssFeedProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.LoginRssFeedProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LoginRssFeedProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.LoginRssFeedProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LoginRssFeedProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.LoginRssFeedProps.internalBrowser

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.LoginRssFeedProps.show

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.LoginRssFeedProps.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.LoginRssFeedProps"
}

### gui.GuiSettings.PostBattleExchangeProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PostBattleExchangeProps(enabled, url)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "enabled", 
    "url"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.GuiSettings.PostBattleExchangeProps._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.PostBattleExchangeProps"
}

### gui.GuiSettings.PostBattleExchangeProps._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PostBattleExchangeProps object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.PostBattleExchangeProps"
}

### gui.GuiSettings.PostBattleExchangeProps._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PostBattleExchangeProps object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.GuiSettings.PostBattleExchangeProps"
}

### gui.GuiSettings.PostBattleExchangeProps.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.PostBattleExchangeProps"
}

### gui.GuiSettings.PostBattleExchangeProps.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings.PostBattleExchangeProps"
}

### gui.GuiSettings.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.GuiSettings.VIDEO_SETTINGS_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.GuiSettings._MacrosValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MacrosValue(macros, dictValue)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dictValue", 
    "macros"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.GuiSettings._MacrosValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.GuiSettings._MacrosValue"
}

### gui.GuiSettings._MacrosValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MacrosValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.GuiSettings._MacrosValue"
}

### gui.GuiSettings._MacrosValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MacrosValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.GuiSettings._MacrosValue"
}

### gui.GuiSettings._MacrosValue.dictValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings._MacrosValue"
}

### gui.GuiSettings._MacrosValue.macros

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.GuiSettings._MacrosValue"
}

### gui.GuiSettings._convertEULASetting

- Kind: function
- Signature: (_, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings._convertToNamedTuple

- Kind: function
- Signature: (settings, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings._convertVector4ToTuple

- Kind: function
- Signature: (_, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings._logger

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

### gui.GuiSettings._readItemMacros

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings._readMacros

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings.getClientLanguage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.GuiSettings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.GuiSettings.BrowserProps — DECLARES_METHOD → gui.GuiSettings.BrowserProps._asdict (Runtime class dictionary)
- gui.GuiSettings.BrowserProps — DECLARES_METHOD → gui.GuiSettings.BrowserProps._make (Runtime class dictionary)
- gui.GuiSettings.BrowserProps — DECLARES_METHOD → gui.GuiSettings.BrowserProps._replace (Runtime class dictionary)
- gui.GuiSettings.BrowserProps — DECLARES_PROPERTY → gui.GuiSettings.BrowserProps.params (Runtime property descriptor)
- gui.GuiSettings.BrowserProps — DECLARES_PROPERTY → gui.GuiSettings.BrowserProps.url (Runtime property descriptor)
- gui.GuiSettings.BrowserProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.GuiSettings.EULAProps — DECLARES_PROPERTY → gui.GuiSettings.EULAProps.full (Runtime property descriptor)
- gui.GuiSettings.EULAProps — DECLARES_PROPERTY → gui.GuiSettings.EULAProps.url (Runtime property descriptor)
- gui.GuiSettings.EULAProps — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.GuiSettings.EasterEggProps — DECLARES_METHOD → gui.GuiSettings.EasterEggProps._asdict (Runtime class dictionary)
- gui.GuiSettings.EasterEggProps — DECLARES_METHOD → gui.GuiSettings.EasterEggProps._make (Runtime class dictionary)
- gui.GuiSettings.EasterEggProps — DECLARES_METHOD → gui.GuiSettings.EasterEggProps._replace (Runtime class dictionary)
- gui.GuiSettings.EasterEggProps — DECLARES_PROPERTY → gui.GuiSettings.EasterEggProps.enabled (Runtime property descriptor)
- gui.GuiSettings.EasterEggProps — DECLARES_PROPERTY → gui.GuiSettings.EasterEggProps.ruLangGroup (Runtime property descriptor)
- gui.GuiSettings.EasterEggProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings._GuiSettings__applyMacros (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings._GuiSettings__checkAndReplaceMacros (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings.checkAndReplaceWebBridgeMacros (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings.checkAndReplaceWebShopMacros (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings.isEmpty (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings.isGuiEnabled (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_METHOD → gui.GuiSettings.GuiSettings.lookup (Runtime class dictionary)
- gui.GuiSettings.GuiSettings — DECLARES_PROPERTY → gui.GuiSettings.GuiSettings.isShowLanguageBar (Runtime property descriptor)
- gui.GuiSettings.GuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_METHOD → gui.GuiSettings.LoginRssFeedProps._asdict (Runtime class dictionary)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_METHOD → gui.GuiSettings.LoginRssFeedProps._make (Runtime class dictionary)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_METHOD → gui.GuiSettings.LoginRssFeedProps._replace (Runtime class dictionary)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_PROPERTY → gui.GuiSettings.LoginRssFeedProps.internalBrowser (Runtime property descriptor)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_PROPERTY → gui.GuiSettings.LoginRssFeedProps.show (Runtime property descriptor)
- gui.GuiSettings.LoginRssFeedProps — DECLARES_PROPERTY → gui.GuiSettings.LoginRssFeedProps.url (Runtime property descriptor)
- gui.GuiSettings.LoginRssFeedProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.GuiSettings.PostBattleExchangeProps — DECLARES_METHOD → gui.GuiSettings.PostBattleExchangeProps._asdict (Runtime class dictionary)
- gui.GuiSettings.PostBattleExchangeProps — DECLARES_METHOD → gui.GuiSettings.PostBattleExchangeProps._make (Runtime class dictionary)
- gui.GuiSettings.PostBattleExchangeProps — DECLARES_METHOD → gui.GuiSettings.PostBattleExchangeProps._replace (Runtime class dictionary)
- gui.GuiSettings.PostBattleExchangeProps — DECLARES_PROPERTY → gui.GuiSettings.PostBattleExchangeProps.enabled (Runtime property descriptor)
- gui.GuiSettings.PostBattleExchangeProps — DECLARES_PROPERTY → gui.GuiSettings.PostBattleExchangeProps.url (Runtime property descriptor)
- gui.GuiSettings.PostBattleExchangeProps — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.GuiSettings.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.GuiSettings._MacrosValue — DECLARES_METHOD → gui.GuiSettings._MacrosValue._asdict (Runtime class dictionary)
- gui.GuiSettings._MacrosValue — DECLARES_METHOD → gui.GuiSettings._MacrosValue._make (Runtime class dictionary)
- gui.GuiSettings._MacrosValue — DECLARES_METHOD → gui.GuiSettings._MacrosValue._replace (Runtime class dictionary)
- gui.GuiSettings._MacrosValue — DECLARES_PROPERTY → gui.GuiSettings._MacrosValue.dictValue (Runtime property descriptor)
- gui.GuiSettings._MacrosValue — DECLARES_PROPERTY → gui.GuiSettings._MacrosValue.macros (Runtime property descriptor)
- gui.GuiSettings._MacrosValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.GuiSettings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.GuiSettings — IMPORTS → constants (Runtime module namespace reference)
- gui.GuiSettings — IMPORTS → gui.macroses (Runtime module namespace reference)
- gui.GuiSettings — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.GuiSettings — IMPORTS → logging (Runtime module namespace reference)
- gui.GuiSettings — IMPORTS → nations (Runtime module namespace reference)
- gui.GuiSettings — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:04Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 51 relationships.
