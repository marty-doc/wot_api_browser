# gui.shared.gui_items.dossier.achievements.mark_of_mastery runtime API

- Module: gui.shared.gui_items.dossier.achievements.mark_of_mastery
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:17Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.mark_of_mastery

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ClassProgressAchievement", 
    "MARK_OF_MASTERY", 
    "MASTERY_IS_NOT_ACHIEVED", 
    "MarkOfMasteryAchievement", 
    "_AB", 
    "absolute_import", 
    "i18n", 
    "isMarkOfMasteryAchieved"
  ]
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL", 
    "_currentProgressValue", 
    "_getUserNameCtx", 
    "_readCurrentProgressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "getI18nValue", 
    "getIconName", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getUserName", 
    "getValue", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MARK_OF_MASTERY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MASTERY_IS_NOT_ACHIEVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement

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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getMarkOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getPrevMarkOfMastery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.setCompDescr

- Kind: method
- Signature: (self, compDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.setPrevMarkOfMastery

- Kind: method
- Signature: (self, prevMarkOfMastery)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement", 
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

### gui.shared.gui_items.dossier.achievements.mark_of_mastery._AB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.achievements.mark_of_mastery.isMarkOfMasteryAchieved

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

- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.ClassProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getCompDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.getPrevMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.setCompDescr (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement.setPrevMarkOfMastery (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery.MarkOfMasteryAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_of_mastery — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:17Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 28 relationships.
