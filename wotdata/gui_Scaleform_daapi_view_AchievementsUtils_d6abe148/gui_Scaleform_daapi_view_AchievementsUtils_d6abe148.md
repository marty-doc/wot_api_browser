# gui.Scaleform.daapi.view.AchievementsUtils runtime API

- Module: gui.Scaleform.daapi.view.AchievementsUtils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:30Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.AchievementsUtils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACHIEVEMENTS_ALIASES", 
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_TYPE", 
    "AchievementsUtils", 
    "MarkOnGunAchievement", 
    "RECORD_CONFIGS", 
    "absolute_import", 
    "division", 
    "isRareAchievement"
  ]
}

### gui.Scaleform.daapi.view.AchievementsUtils.ACHIEVEMENTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BEIGE_COUNTER", 
    "GREY_COUNTER", 
    "RED_COUNTER", 
    "YELLOW_COUNTER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.AchievementsUtils.ACHIEVEMENT_SECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTION", 
    "ALL", 
    "BATTLE", 
    "CLASS", 
    "EPIC", 
    "GROUP", 
    "MEMORIAL", 
    "SPECIAL"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.AchievementsUtils.ACHIEVEMENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CLASS", 
    "CUSTOM", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getBattleResultAchievementData", 
    "getCommonAchievementData", 
    "getCounterType", 
    "packAchievement", 
    "packAchievementList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getBattleResultAchievementData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "achievement", 
      "aType", 
      "customData", 
      "isUnique"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getCommonAchievementData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "achievement", 
      "dossierType", 
      "dossierCompDescr", 
      "iconAlpha"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getCounterType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievement", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.packAchievement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "achievement", 
      "dossierType", 
      "dossierCompDescr", 
      "isDossierForCurrentUser", 
      "defaultShowProgress", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.packAchievementList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "target", 
      "dossierType", 
      "dossierCompactDescriptor", 
      "isDossierForCurrentUser", 
      "defaultShowProgress", 
      "defaultSeriesCounter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/AchievementsUtils.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IT_95X85", 
    "_MarkOnGunAchievement__damageRating", 
    "_MarkOnGunAchievement__getIconPath", 
    "_MarkOnGunAchievement__nationId", 
    "_getActualName", 
    "_readDamageRating", 
    "_readVehicleNationID", 
    "getDamageRating", 
    "getI18nValue", 
    "getIcons", 
    "getUserCondition", 
    "getVehicleNationID", 
    "setDamageRating", 
    "setVehicleNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath

- Kind: method
- Signature: (self, dir_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dir_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._readDamageRating

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._readVehicleNationID

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getDamageRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getVehicleNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.setDamageRating

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.setVehicleNationID

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_on_gun.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.AchievementsUtils.isRareAchievement

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievement"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/__init__.py", 
    "first_line": 34, 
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

- gui.Scaleform.daapi.view.AchievementsUtils.ACHIEVEMENTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getBattleResultAchievementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getCommonAchievementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.getCounterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.packAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils.packAchievementList (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.AchievementsUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._getActualName (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._readDamageRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement._readVehicleNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getDamageRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getI18nValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getUserCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.getVehicleNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.setDamageRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — DECLARES_METHOD → gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement.setVehicleNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.AchievementsUtils.MarkOnGunAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:30Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 19 relationships.
