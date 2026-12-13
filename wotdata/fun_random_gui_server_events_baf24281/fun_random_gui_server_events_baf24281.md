# fun_random.gui.server_events runtime API

- Module: fun_random.gui.server_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:14Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.server_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FunProgressionTriggerQuestBuilder", 
    "FunProgressionUnlimitedTriggerQuestBuilder", 
    "absolute_import", 
    "event_items", 
    "registerFunRandomQuests", 
    "registerQuestBuilder"
  ]
}

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.FunProgressionTriggerQuestBuilder"
}

### fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.FunProgressionTriggerQuestBuilder"
}

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "buildQuest", 
    "isSuitableQuest"
  ], 
  "bases": [
    "gui.server_events.event_items.IQuestBuilder"
  ]
}

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder"
}

### fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest

- Kind: method
- Signature: (cls, questType, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder"
}

### fun_random.gui.server_events.registerFunRandomQuests

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.server_events.registerQuestBuilder

- Kind: function
- Signature: (questBuilder)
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

- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.FunProgressionTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionTriggerQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.buildQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder — DECLARES_METHOD → fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder.isSuitableQuest (Runtime class dictionary)
- fun_random.gui.server_events.FunProgressionUnlimitedTriggerQuestBuilder — INHERITS → gui.server_events.event_items.IQuestBuilder (Runtime class __bases__)
- fun_random.gui.server_events — IMPORTS → fun_random.gui.server_events.event_items (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:31Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
