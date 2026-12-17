# gui.shared.gui_items.dossier.factories runtime API

- Module: gui.shared.gui_items.dossier.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:23Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "HONORED_RANK_RECORD", 
    "LoyalServiceAchievement", 
    "RARE_STORAGE_RECORD", 
    "_", 
    "_AB", 
    "_ACHIEVEMENTS_BY_BLOCK", 
    "_ACHIEVEMENTS_BY_NAME", 
    "_ACHIEVEMENTS_BY_TYPE", 
    "_AchieveFactory", 
    "_BlockAchieveFactory", 
    "_CustomAchieveFactory", 
    "_NationAchieveFactory", 
    "_RareAchievesFactory", 
    "_SequenceAchieveFactory", 
    "_abstract_achievements", 
    "_as", 
    "_nID", 
    "absolute_import", 
    "getAchieveType", 
    "getAchievementFactory", 
    "nations", 
    "viewitems"
  ]
}

### gui.shared.gui_items.dossier.factories.ACHIEVEMENT_TYPE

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

### gui.shared.gui_items.dossier.factories.LoyalServiceAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getUserDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement"
  ]
}

### gui.shared.gui_items.dossier.factories.LoyalServiceAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories.LoyalServiceAchievement", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/achievements/loyal_service.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.dossier.factories._AB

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

### gui.shared.gui_items.dossier.factories._AchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "create", 
    "get", 
    "getAchieveClass", 
    "getBlock", 
    "getDossier", 
    "getName", 
    "isInDossier", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.get

- Kind: method
- Signature: (cls, achieveClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achieveClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.getAchieveClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.getDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._AchieveFactory.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._AchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "create", 
    "get"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._BlockAchieveFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._BlockAchieveFactory.get

- Kind: method
- Signature: (cls, achieveClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._BlockAchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achieveClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "create", 
    "get"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._CustomAchieveFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._CustomAchieveFactory.get

- Kind: method
- Signature: (cls, achieveClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._CustomAchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achieveClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._NationAchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "get", 
    "getNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "achieveClass", 
      "nationID"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._NationAchieveFactory.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._NationAchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._RareAchievesFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "get", 
    "isValid"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.factories._RareAchievesFactory.get

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._RareAchievesFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._RareAchievesFactory.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._RareAchievesFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "create", 
    "get", 
    "isInDossier"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.factories._AchieveFactory"
  ]
}

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.get

- Kind: method
- Signature: (cls, achieveClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "achieveClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.factories._SequenceAchieveFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories._nID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.dossier.factories.getAchieveType

- Kind: function
- Signature: (record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.dossier.factories.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.factories.LoyalServiceAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.factories.LoyalServiceAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories.LoyalServiceAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.getAchieveClass (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.getDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._AchieveFactory.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._AchieveFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._BlockAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._BlockAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._BlockAchieveFactory — INHERITS → gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._CustomAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._CustomAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._CustomAchieveFactory — INHERITS → gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._NationAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._NationAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._NationAchieveFactory.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._NationAchieveFactory — INHERITS → gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._RareAchievesFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._RareAchievesFactory.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._RareAchievesFactory — INHERITS → gui.shared.gui_items.dossier.factories._SequenceAchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.create (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.get (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory — DECLARES_METHOD → gui.shared.gui_items.dossier.factories._SequenceAchieveFactory.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.factories._SequenceAchieveFactory — INHERITS → gui.shared.gui_items.dossier.factories._AchieveFactory (Runtime class __bases__)
- gui.shared.gui_items.dossier.factories — IMPORTS → gui.shared.gui_items.dossier.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier.factories — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract (Runtime module namespace reference)
- gui.shared.gui_items.dossier.factories — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:23Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 31 relationships.
