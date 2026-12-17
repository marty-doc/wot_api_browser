# grinch.user_quests.quests_sorting runtime API

- Module: grinch.user_quests.quests_sorting
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:51Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### grinch.user_quests.quests_sorting

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "WINTER_RAID_GROUP_ID", 
    "absolute_import", 
    "registerGrinchQuestsSorting", 
    "registerQuestsGroupSortingFunc", 
    "statusOrderedQuestsSortFunc", 
    "typing"
  ]
}

### grinch.user_quests.quests_sorting.WINTER_RAID_GROUP_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.user_quests.quests_sorting.registerGrinchQuestsSorting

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
    "filename": "grinch/scripts/client/grinch/user_quests/quests_sorting.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.user_quests.quests_sorting.registerQuestsGroupSortingFunc

- Kind: function
- Signature: (groupID, sortFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupID", 
      "sortFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.user_quests.quests_sorting.statusOrderedQuestsSortFunc

- Kind: function
- Signature: (q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "q"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/user_quests/quests_sorting.py", 
    "first_line": 13, 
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

- grinch.user_quests.quests_sorting — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:51Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
