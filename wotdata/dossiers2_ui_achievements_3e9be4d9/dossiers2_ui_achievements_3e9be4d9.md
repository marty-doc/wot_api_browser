# dossiers2.ui.achievements runtime API

- Module: dossiers2.ui.achievements
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:22Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### dossiers2.ui.achievements

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "ACHIEVEMENT_BLOCK", 
    "ACHIEVEMENT_MODE", 
    "ACHIEVEMENT_SECTION", 
    "ACHIEVEMENT_SECTIONS_INDICES", 
    "ACHIEVEMENT_SECTIONS_ORDER", 
    "ACHIEVEMENT_TYPE", 
    "BADGES_BLOCK", 
    "BATTLE_ACHIEVES_RIGHT", 
    "BATTLE_ACHIEVES_WITH_RIBBON", 
    "BATTLE_APPROACHABLE_ACHIEVES", 
    "BATTLE_HERO_TEXTS", 
    "DEFAULT_WEIGHT", 
    "FORT_BATTLE_ACHIEVES_RIGHT", 
    "HONORED_RANK_RECORD", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_RECORD", 
    "MARK_ON_GUN", 
    "MARK_ON_GUN_RECORD", 
    "RARE_STORAGE_RECORD", 
    "SoftException", 
    "_AB", 
    "_AM", 
    "_AS", 
    "_AT", 
    "_MODE_CONVERTER", 
    "absolute_import", 
    "getMode", 
    "getSection", 
    "getType", 
    "getWeight", 
    "init", 
    "makeAchievesStorageName", 
    "resource_helper"
  ]
}

### dossiers2.ui.achievements.ACHIEVEMENT_BLOCK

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

### dossiers2.ui.achievements.ACHIEVEMENT_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

### dossiers2.ui.achievements.ACHIEVEMENT_SECTION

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

### dossiers2.ui.achievements.ACHIEVEMENT_TYPE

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

### dossiers2.ui.achievements.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.achievements.DEFAULT_WEIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### dossiers2.ui.achievements.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### dossiers2.ui.achievements.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.achievements.MARK_OF_MASTERY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.achievements.MARK_ON_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### dossiers2.ui.achievements.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### dossiers2.ui.achievements._AB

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

### dossiers2.ui.achievements._AM

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC_BATTLE", 
    "HISTORICAL", 
    "RANDOM", 
    "RANKED", 
    "RATED_7X7", 
    "TEAM_7X7"
  ], 
  "bases": []
}

### dossiers2.ui.achievements._AS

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

### dossiers2.ui.achievements._AT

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

### dossiers2.ui.achievements.getMode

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
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.achievements.getSection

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
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.achievements.getType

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

### dossiers2.ui.achievements.getWeight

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
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.achievements.init

- Kind: function
- Signature: (achievesMappingXmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "achievesMappingXmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dossiers2.ui.achievements.makeAchievesStorageName

- Kind: function
- Signature: (block)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "block"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/ui/achievements.py", 
    "first_line": 93, 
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

- dossiers2.ui.achievements.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- dossiers2.ui.achievements — IMPORTS → resource_helper (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:22Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 2 relationships.
