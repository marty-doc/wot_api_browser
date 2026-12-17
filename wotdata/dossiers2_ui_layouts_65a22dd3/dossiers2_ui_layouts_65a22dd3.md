# dossiers2.ui.layouts runtime API

- Module: dossiers2.ui.layouts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:22Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### dossiers2.ui.layouts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCOUNT_ACHIEVEMENT_LAYOUT", 
    "CHRISTMAS_QUESTS_GROUP", 
    "CLUB_ACHIEVEMENT_LAYOUT", 
    "DOSSIER_TYPE", 
    "FALLOUT_ACHIEVEMENTS_BLOCK_LAYOUT", 
    "FORT_ACHIEVEMENT_LAYOUT", 
    "HE17_QUESTS_GROUP", 
    "HISTORY_BATTLEFIELD_GROUP", 
    "IBlockBuilderWithRecordsLayout", 
    "IGNORED_BY_BATTLE_RESULTS", 
    "MECH_ENGINEER_GROUP", 
    "NEAREST_ACHIEVEMENTS", 
    "NY18_QUESTS_GROUP", 
    "PERSONAL_MISSIONS_GROUP", 
    "RATED7x7_ACHIEVEMENT_LAYOUT", 
    "TANKMAN_ACHIEVEMENT_LAYOUT", 
    "TANK_EXPERT_GROUP", 
    "VEHICLE_ACHIEVEMENT_LAYOUT", 
    "VEHICLE_COLLECTOR_GROUP", 
    "_", 
    "_7x7", 
    "_AB", 
    "_COMMON_DOSSIERS_TYPE", 
    "_CUSTOM_ACHIEVES", 
    "_EXCLUDED_ACHIEVES", 
    "_HIST_BATTLEFIELD_POSTFIX", 
    "_MECH_ENGINEER_PREFIX", 
    "_MODE_ACHIEVEMENTS", 
    "_TANK_EXPERT_PREFIX", 
    "_VEHICLE_COLLECTOR_PREFIX", 
    "_buildComLayoutSet", 
    "_epicBattle", 
    "_fallout", 
    "_getComLayoutRecordID", 
    "_layoutsMap", 
    "_nID", 
    "_single", 
    "_single7x7", 
    "_total", 
    "absolute_import", 
    "achievements", 
    "com_layouts", 
    "defaultdict", 
    "getAchievementsByMode", 
    "getAchievementsLayout", 
    "init", 
    "isAchievementRegistered", 
    "nations", 
    "recordKey", 
    "records", 
    "viewitems", 
    "viewvalues"
  ]
}

### dossiers2.ui.layouts.DOSSIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "build", 
    "name", 
    "recordsLayout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout.build

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dossierDescr", 
      "compDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/dossiers2/common/DossierBlockBuilders.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._7x7

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._AB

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

### dossiers2.ui.layouts._COMMON_DOSSIERS_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.ui.layouts._HIST_BATTLEFIELD_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._MECH_ENGINEER_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._TANK_EXPERT_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._VEHICLE_COLLECTOR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.layouts._buildComLayoutSet

- Kind: function
- Signature: (dossierType, comLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dossierType", 
      "comLayout"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._epicBattle

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._fallout

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._getComLayoutRecordID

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
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._nID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.ui.layouts._single

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._single7x7

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts._total

- Kind: function
- Signature: (achieveName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achieveName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts.defaultdict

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

### dossiers2.ui.layouts.getAchievementsByMode

- Kind: function
- Signature: (mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts.getAchievementsLayout

- Kind: function
- Signature: (dossierType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dossierType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts.init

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
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts.isAchievementRegistered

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
    "filename": "scripts/common/dossiers2/ui/layouts.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.layouts.viewitems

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

### dossiers2.ui.layouts.viewvalues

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

- dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout — DECLARES_METHOD → dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.ui.layouts.IBlockBuilderWithRecordsLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- dossiers2.ui.layouts.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- dossiers2.ui.layouts — IMPORTS → dossiers2.custom.layouts (Runtime module namespace reference)
- dossiers2.ui.layouts — IMPORTS → dossiers2.custom.records (Runtime module namespace reference)
- dossiers2.ui.layouts — IMPORTS → dossiers2.ui.achievements (Runtime module namespace reference)
- dossiers2.ui.layouts — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:22Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 7 relationships.
