# gui.shared.gui_items.dossier.achievements runtime API

- Module: gui.shared.gui_items.dossier.achievements
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:04Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "MarkOfMasteryAchievement", 
    "MarkOnGunAchievement", 
    "absolute_import", 
    "abstract", 
    "class_progress", 
    "class_progress_achvs", 
    "isMarkOfMasteryAchieved", 
    "loyal_service", 
    "mark_of_mastery", 
    "mark_on_gun", 
    "nation_specific", 
    "nation_specific_achvs", 
    "ready_for_battle", 
    "ready_for_battle_achvs", 
    "regular", 
    "regular_achvs", 
    "regular_ext", 
    "regular_ext_achvs", 
    "series", 
    "series_achvs", 
    "simple_progress", 
    "simple_progress_achvs", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MARK_OF_MASTERY", 
    "_MarkOfMasteryAchievement__compDescr", 
    "_MarkOfMasteryAchievement__prevMarkOfMastery", 
    "_getUserNameCtx", 
    "getCompDescr", 
    "getIconName", 
    "getMarkOfMastery", 
    "getPrevMarkOfMastery", 
    "setCompDescr", 
    "setPrevMarkOfMastery"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getMarkOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getPrevMarkOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.setCompDescr

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.setPrevMarkOfMastery

- Kind: method
- Signature: (self, prevMarkOfMastery)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevMarkOfMastery"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement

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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath

- Kind: method
- Signature: (self, dir_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._readDamageRating

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._readVehicleNationID

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getDamageRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getVehicleNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.setDamageRating

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.setVehicleNationID

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement", 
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

### gui.shared.gui_items.dossier.achievements.isMarkOfMasteryAchieved

- Kind: function
- Signature: (markOfMasterVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markOfMasterVal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.py", 
    "first_line": 12, 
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

- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getCompDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.getPrevMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.setCompDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement.setPrevMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOfMasteryAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._readDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement._readVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.getVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.setDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement.setVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.MarkOnGunAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.class_progress_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.loyal_service (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.mark_of_mastery (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.mark_on_gun (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.nation_specific_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.ready_for_battle_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.regular_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.regular_ext_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.series_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.simple_progress_achvs (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:04Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 39 relationships.
