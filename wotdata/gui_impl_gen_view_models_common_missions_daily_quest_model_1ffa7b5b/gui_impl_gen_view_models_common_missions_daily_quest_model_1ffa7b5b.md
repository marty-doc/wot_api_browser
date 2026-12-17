# gui.impl.gen.view_models.common.missions.daily_quest_model runtime API

- Module: gui.impl.gen.view_models.common.missions.daily_quest_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:35Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.common.missions.daily_quest_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DailyQuestModel", 
    "QuestModel"
  ]
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/daily_quest_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "bonusCondition", 
    "getBonusConditionType", 
    "getBonuses", 
    "getBonusesType", 
    "getPostBattleConditionType", 
    "getPreBattleConditionType", 
    "postBattleCondition", 
    "preBattleCondition", 
    "setBonuses"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.event_model.EventModel"
  ]
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.bonusCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel"
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonusConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getPostBattleConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getPreBattleConditionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.postBattleCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel"
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.preBattleCondition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel"
}

### gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/quest_model.py", 
    "first_line": 55, 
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

- gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.DailyQuestModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonusConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonuses (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getPostBattleConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.getPreBattleConditionType (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_METHOD → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.setBonuses (Runtime class dictionary)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_PROPERTY → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.bonusCondition (Runtime property descriptor)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_PROPERTY → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.postBattleCondition (Runtime property descriptor)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — DECLARES_PROPERTY → gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel.preBattleCondition (Runtime property descriptor)
- gui.impl.gen.view_models.common.missions.daily_quest_model.QuestModel — INHERITS → gui.impl.gen.view_models.common.missions.event_model.EventModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:35Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
