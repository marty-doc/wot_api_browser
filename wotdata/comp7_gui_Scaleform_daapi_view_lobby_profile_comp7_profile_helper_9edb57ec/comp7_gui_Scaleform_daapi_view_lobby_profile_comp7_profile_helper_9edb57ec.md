# comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper runtime API

- Module: comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:14Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX", 
    "COMP7_ARCHIVE_NAMES", 
    "COMP7_SEASON_DROPDOWN_KEY_PREFIX", 
    "COMP7_SEASON_NUMBERS", 
    "DropdownData", 
    "absolute_import", 
    "getArchiveName", 
    "getBattleHandlers", 
    "getDropdownKeyByArchiveName", 
    "getDropdownKeyBySeason", 
    "getSeasonName", 
    "isComp7Archive", 
    "isComp7Season"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.COMP7_ARCHIVE_DROPDOWN_KEY_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.COMP7_SEASON_DROPDOWN_KEY_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DropdownData(useSelf, funcName, params)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "funcName", 
    "params", 
    "useSelf"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DropdownData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DropdownData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.funcName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.useSelf

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData"
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.getArchiveName

- Kind: function
- Signature: (battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.getBattleHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.getDropdownKeyByArchiveName

- Kind: function
- Signature: (archiveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.getDropdownKeyBySeason

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.getSeasonName

- Kind: function
- Signature: (battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.isComp7Archive

- Kind: function
- Signature: (battleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.isComp7Season

- Kind: function
- Signature: (battleType)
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

- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._asdict (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._make (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_METHOD → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData._replace (Runtime class dictionary)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.funcName (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.params (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — DECLARES_PROPERTY → comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData.useSelf (Runtime property descriptor)
- comp7.gui.Scaleform.daapi.view.lobby.profile.comp7_profile_helper.DropdownData — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:14Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 7 relationships.
