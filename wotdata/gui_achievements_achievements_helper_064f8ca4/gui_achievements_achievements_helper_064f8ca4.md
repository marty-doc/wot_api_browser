# gui.achievements.achievements_helper runtime API

- Module: gui.achievements.achievements_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:33Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### gui.achievements.achievements_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT_TYPE", 
    "AchievementModel", 
    "AchievementSectionModel", 
    "AchievementType", 
    "COUNTER_TYPE_MAP", 
    "CounterType", 
    "DB_ID_TO_RECORD", 
    "RECORD_DB_IDS", 
    "_ACHIEVEMENT_TYPE_MAP", 
    "convertAchievementsToDbIds", 
    "convertDbIdsToAchievements", 
    "fillAchievementModel", 
    "fillAchievementSectionModel", 
    "isRareAchievement"
  ]
}

### gui.achievements.achievements_helper.ACHIEVEMENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.achievements.achievements_helper.AchievementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBlock", 
    "getCounterType", 
    "getIsNew", 
    "getName", 
    "getRareBigIconId", 
    "getRareIconId", 
    "getResourceName", 
    "getType", 
    "getValue", 
    "setBlock", 
    "setCounterType", 
    "setIsNew", 
    "setName", 
    "setRareBigIconId", 
    "setRareIconId", 
    "setResourceName", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.achievements.achievements_helper.AchievementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getCounterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getRareBigIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getRareIconId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setBlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setCounterType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setRareBigIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setRareIconId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setResourceName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getType", 
    "setAchievements", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.achievements.achievements_helper.AchievementSectionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementSectionModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.achievements.achievements_helper.AchievementSectionModel"
}

### gui.achievements.achievements_helper.AchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CLASS", 
    "CUSTOM", 
    "RARE", 
    "REPEATABLE", 
    "SERIES", 
    "SINGLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.achievements.achievements_helper.CounterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "NONE", 
    "SERIES", 
    "SIMPLE", 
    "STAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.achievements.achievements_helper.convertAchievementsToDbIds

- Kind: function
- Signature: (achivements)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.achievements.achievements_helper.convertDbIdsToAchievements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.achievements.achievements_helper.fillAchievementModel

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.achievements.achievements_helper.fillAchievementSectionModel

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.achievements.achievements_helper.isRareAchievement

- Kind: function
- Signature: (achievement)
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

- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel._initialize (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getBlock (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getCounterType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getIsNew (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getRareBigIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getRareIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getResourceName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.getValue (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setBlock (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setCounterType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setIsNew (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setRareBigIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setRareIconId (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setResourceName (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementModel.setValue (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel._initialize (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel.getAchievements (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel.getAchievementsType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel.getType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel.setAchievements (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — DECLARES_METHOD → gui.achievements.achievements_helper.AchievementSectionModel.setType (Runtime class dictionary)
- gui.achievements.achievements_helper.AchievementSectionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.achievements.achievements_helper.AchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.achievements.achievements_helper.CounterType — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:33Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 29 relationships.
