# grinch.user_quests.quests_sorting runtime API

- Module: grinch.user_quests.quests_sorting
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:47Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### grinch.user_quests.quests_sorting

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
}

### grinch.user_quests.quests_sorting.registerQuestsGroupSortingFunc

- Kind: function
- Signature: (groupID, sortFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.user_quests.quests_sorting.statusOrderedQuestsSortFunc

- Kind: function
- Signature: (q)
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

- grinch.user_quests.quests_sorting — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:15Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
