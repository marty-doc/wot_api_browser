# uilogging.newbie_hints.constants runtime API

- Module: uilogging.newbie_hints.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:00Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### uilogging.newbie_hints.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AimSetting", 
    "CheckBoxState", 
    "Enum", 
    "FEATURE_NEWBIE_HINTS", 
    "FEATURE_NEWBIE_HINTS_SETTINGS", 
    "NEWBIE_HINTS_RETICLE_MAPPING", 
    "NEWBIE_SETTINGS_RETICLE_PARAMS", 
    "NewbieHintsLogActions", 
    "NewbieHintsLogItems", 
    "NewbieHintsLogViews", 
    "SETTINGS_CHECKBOX_KEYS_MAPPING", 
    "SettingsNewbieTooltips", 
    "TOOLTIP_ID_MAPPING", 
    "TOOLTIP_MIN_VIEW_TIME", 
    "absolute_import", 
    "settings_constants"
  ]
}

### uilogging.newbie_hints.constants.AimSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OPTIONS", 
    "VIRTUAL_OPTIONS", 
    "_get", 
    "_set", 
    "fromAccountSettings", 
    "pack"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageAccountSetting"
  ]
}

### uilogging.newbie_hints.constants.AimSetting._get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.newbie_hints.constants.AimSetting._set

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.newbie_hints.constants.AimSetting.fromAccountSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.newbie_hints.constants.AimSetting.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.newbie_hints.constants.AimSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/options.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.newbie_hints.constants.CheckBoxState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLE", 
    "ENABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.newbie_hints.constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.newbie_hints.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.newbie_hints.constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### uilogging.newbie_hints.constants.FEATURE_NEWBIE_HINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.newbie_hints.constants.FEATURE_NEWBIE_HINTS_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.newbie_hints.constants.NewbieHintsLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "APPLY", 
    "CLICK", 
    "WATCHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.newbie_hints.constants.NewbieHintsLogItems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BTN_RESET_VIEWED_HINTS", 
    "CHECKBOX_INBATTLE_HINTS", 
    "CHECKBOX_PREBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS", 
    "TOOLTIP_SETTINGS_INBATTLE_HINTS_RESET", 
    "TOOLTIP_SETTINGS_PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.newbie_hints.constants.NewbieHintsLogViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "SETTINGS", 
    "SETTINGS_ARCADE", 
    "SETTINGS_SNIPER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.newbie_hints.constants.SettingsNewbieTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INBATTLE_HINTS", 
    "INBATTLE_HINTS_RESET", 
    "PREBATTLE_HINTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### uilogging.newbie_hints.constants.TOOLTIP_MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- uilogging.newbie_hints.constants.AimSetting — DECLARES_METHOD → uilogging.newbie_hints.constants.AimSetting._get (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting — DECLARES_METHOD → uilogging.newbie_hints.constants.AimSetting._set (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting — DECLARES_METHOD → uilogging.newbie_hints.constants.AimSetting.fromAccountSettings (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting — DECLARES_METHOD → uilogging.newbie_hints.constants.AimSetting.pack (Runtime class dictionary)
- uilogging.newbie_hints.constants.AimSetting — INHERITS → account_helpers.settings_core.options.StorageAccountSetting (Runtime class __bases__)
- uilogging.newbie_hints.constants.CheckBoxState — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.CheckBoxState — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.Enum — DECLARES_METHOD → uilogging.newbie_hints.constants.Enum._convert (Runtime class dictionary)
- uilogging.newbie_hints.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogActions — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogItems — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogItems — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogViews — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.NewbieHintsLogViews — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants.SettingsNewbieTooltips — INHERITS → __builtin__.str (Runtime class __bases__)
- uilogging.newbie_hints.constants.SettingsNewbieTooltips — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.newbie_hints.constants — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:00Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.
