# gui.shared.missions.packers.conditions runtime API

- Module: gui.shared.missions.packers.conditions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:28Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.shared.missions.packers.conditions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BattlesCountFormatter", 
    "BonusConditionPacker", 
    "CONDITION_DEFAULT_NAME", 
    "CONDITION_GROUP_AND", 
    "CONDITION_GROUP_NOP", 
    "CONDITION_GROUP_NOT", 
    "CONDITION_GROUP_OR", 
    "CONDITION_GROUP_TYPE_LIST", 
    "CONDITION_ICON", 
    "CONDITION_SPECIFIC_TYPE_LIST", 
    "CONDITION_TYPE_LIST", 
    "ChallengePostBattleConditionPacker", 
    "ChallengePostBattleConditionsFormatter", 
    "ConditionGroupModel", 
    "FORMATTER_IDS", 
    "FormattableField", 
    "MISSIONS_ALIASES", 
    "MissionsBonusConditionsFormatter", 
    "PlainTextFormatter", 
    "PostBattleConditionPacker", 
    "PreFormattedCondition", 
    "PreFormattedConditionModelPacker", 
    "PreformattedConditionModel", 
    "R", 
    "SoftException", 
    "UIConditionPacker", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "formatters", 
    "getDefaultBattlesCountFormatter", 
    "getDefaultBonusCondPacker", 
    "getDefaultConditionGroupModel", 
    "getDefaultMissionsBonusConditionsFormatter", 
    "getDefaultPlainTextFormatter", 
    "getDefaultPostBattleCondFormatter", 
    "getDefaultPreBattleCondFormatter", 
    "getDefaultPreFormattedConditionModelPacker", 
    "getDefaultPreformattedConditionModel", 
    "getDefaultVehicleCondFormatter", 
    "logging", 
    "postbattle", 
    "prebattle", 
    "typing", 
    "vehicle"
  ]
}

### gui.shared.missions.packers.conditions.BattlesCountFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.bonus._CumulativeResultFormatter"
  ]
}

### gui.shared.missions.packers.conditions.BattlesCountFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.BattlesCountFormatter"
}

### gui.shared.missions.packers.conditions.BattlesCountFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.BattlesCountFormatter"
}

### gui.shared.missions.packers.conditions.BonusConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "packWithPostBattleCondCheck"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### gui.shared.missions.packers.conditions.BonusConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

### gui.shared.missions.packers.conditions.BonusConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

### gui.shared.missions.packers.conditions.BonusConditionPacker.packWithPostBattleCondCheck

- Kind: method
- Signature: (self, event, model, isPostBattleConditionPresent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.BonusConditionPacker"
}

### gui.shared.missions.packers.conditions.CONDITION_DEFAULT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.conditions.CONDITION_GROUP_AND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.conditions.CONDITION_GROUP_NOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.conditions.CONDITION_GROUP_NOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.conditions.CONDITION_GROUP_OR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.missions.packers.conditions.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### gui.shared.missions.packers.conditions.ChallengePostBattleConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
  ]
}

### gui.shared.missions.packers.conditions.ChallengePostBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.shared.missions.packers.conditions.ConditionGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### gui.shared.missions.packers.conditions.ConditionGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

### gui.shared.missions.packers.conditions.ConditionGroupModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

### gui.shared.missions.packers.conditions.ConditionGroupModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.ConditionGroupModel"
}

### gui.shared.missions.packers.conditions.FORMATTER_IDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX", 
    "COMPLEX_RELATION", 
    "CUMULATIVE", 
    "DESCRIPTION", 
    "RELATION", 
    "SIMPLE_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.conditions.FormattableField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FormattableField(formatterID, args)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "formatterID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.missions.packers.conditions.FormattableField._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

### gui.shared.missions.packers.conditions.FormattableField._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FormattableField object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

### gui.shared.missions.packers.conditions.FormattableField._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FormattableField object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

### gui.shared.missions.packers.conditions.FormattableField.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

### gui.shared.missions.packers.conditions.FormattableField.formatterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.FormattableField"
}

### gui.shared.missions.packers.conditions.MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ACHIEVEMENT_RENDERER", 
    "ALTERNATIVE_CONDITIONS_SEPARATOR", 
    "ANG_GROUP_BIG_LINKAGE", 
    "ANG_GROUP_DETAILED_LINKAGE", 
    "ANG_GROUP_LINKAGE", 
    "BATTLE_CONDITION", 
    "BATTLE_CONDITION_SMALL", 
    "CUMULATIVE", 
    "GROUPBY_LEVEL_RENDERER", 
    "GROUPBY_NATION_RENDERER", 
    "GROUPBY_VEHICLE_RENDERER", 
    "GROUPBY_VEH_TYPE_RENDERER", 
    "MINIMIZED_BATTLE_CONDITION", 
    "MINIMIZED_TOKEN_CONDITION", 
    "MISSION_RENDERER_WIDTH_LARGE", 
    "MISSION_RENDERER_WIDTH_SMALL", 
    "MISSION_RENDERER_WIDTH_SWITCH", 
    "NONE", 
    "OR_CONDITIONS_SEPARATOR", 
    "TOKENS_GROUP_BIG_LINKAGE", 
    "TOKEN_CONDITION", 
    "VEHICLE_ITEM_RENDERER", 
    "VEHICLE_TYPE_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.conditions.MissionsBonusConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.shared.missions.packers.conditions.PlainTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_formatters", 
    "getPlainTextFromFormattedField"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.conditions.PlainTextFormatter.getPlainTextFromFormattedField

- Kind: method
- Signature: (cls, formattableField)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PlainTextFormatter"
}

### gui.shared.missions.packers.conditions.PostBattleConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "getPlayBattleCondition", 
    "packDefaultCondition"
  ], 
  "bases": [
    "gui.shared.missions.packers.conditions.UIConditionPacker"
  ]
}

### gui.shared.missions.packers.conditions.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

### gui.shared.missions.packers.conditions.PostBattleConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

### gui.shared.missions.packers.conditions.PostBattleConditionPacker.getPlayBattleCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

### gui.shared.missions.packers.conditions.PostBattleConditionPacker.packDefaultCondition

- Kind: method
- Signature: (cls, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PostBattleConditionPacker"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PreForamttedCondition(titleData, descrData, iconKey, current, total, earned, progressData, conditionData, progressType, sortKey, progressID)

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditionData", 
    "current", 
    "descrData", 
    "earned", 
    "iconKey", 
    "progressData", 
    "progressID", 
    "progressType", 
    "sortKey", 
    "titleData", 
    "total"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.missions.packers.conditions.PreFormattedCondition._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PreForamttedCondition object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PreForamttedCondition object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.conditionData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.current

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.descrData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.earned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.iconKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.progressType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.sortKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.titleData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedCondition.total

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedCondition"
}

### gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker.pack

- Kind: method
- Signature: (preFormattedConditionTuple, conditionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCurrent", 
    "getDescrData", 
    "getEarned", 
    "getIconKey", 
    "getProgressType", 
    "getSortKey", 
    "getTitleData", 
    "getTotal", 
    "setCurrent", 
    "setDescrData", 
    "setEarned", 
    "setIconKey", 
    "setProgressType", 
    "setSortKey", 
    "setTitleData", 
    "setTotal"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getDescrData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getProgressType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getTitleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.getTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setCurrent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setDescrData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setProgressType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setSortKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setTitleData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.PreformattedConditionModel.setTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.PreformattedConditionModel"
}

### gui.shared.missions.packers.conditions.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.shared.missions.packers.conditions.UIConditionPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_convertConditionIntoPreFormattedCondition", 
    "_pack", 
    "_packConditions", 
    "_travers", 
    "_traversCondition", 
    "_traversConditionGroup", 
    "_traversConditionItemsList", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.missions.packers.conditions.UIConditionPacker._convertConditionIntoPreFormattedCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._packConditions

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._travers

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._traversCondition

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionGroup

- Kind: method
- Signature: (self, ctx, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionItemsList

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions.UIConditionPacker.pack

- Kind: method
- Signature: (self, event, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.missions.packers.conditions.UIConditionPacker"
}

### gui.shared.missions.packers.conditions._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.missions.packers.conditions.getDefaultBattlesCountFormatter

- Kind: function
- Signature: (hasPostBattleConditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultBonusCondPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultConditionGroupModel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultMissionsBonusConditionsFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultPlainTextFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultPostBattleCondFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultPreBattleCondFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultPreFormattedConditionModelPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultPreformattedConditionModel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.missions.packers.conditions.getDefaultVehicleCondFormatter

- Kind: function
- Signature: ()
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

- gui.shared.missions.packers.conditions.BattlesCountFormatter — DECLARES_METHOD → gui.shared.missions.packers.conditions.BattlesCountFormatter._getDescription (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BattlesCountFormatter — DECLARES_METHOD → gui.shared.missions.packers.conditions.BattlesCountFormatter._getIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BattlesCountFormatter — INHERITS → gui.server_events.cond_formatters.bonus._CumulativeResultFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.BonusConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.BonusConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.BonusConditionPacker.packWithPostBattleCondCheck (Runtime class dictionary)
- gui.shared.missions.packers.conditions.BonusConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ChallengePostBattleConditionPacker — INHERITS → gui.shared.missions.packers.conditions.PostBattleConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ChallengePostBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.ConditionGroupModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.ConditionGroupModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.conditions.ConditionGroupModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.ConditionGroupModel.getItems (Runtime class dictionary)
- gui.shared.missions.packers.conditions.ConditionGroupModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.ConditionGroupModel.setItems (Runtime class dictionary)
- gui.shared.missions.packers.conditions.ConditionGroupModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.shared.missions.packers.conditions.FORMATTER_IDS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.FormattableField — DECLARES_METHOD → gui.shared.missions.packers.conditions.FormattableField._asdict (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FormattableField — DECLARES_METHOD → gui.shared.missions.packers.conditions.FormattableField._make (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FormattableField — DECLARES_METHOD → gui.shared.missions.packers.conditions.FormattableField._replace (Runtime class dictionary)
- gui.shared.missions.packers.conditions.FormattableField — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.FormattableField.args (Runtime property descriptor)
- gui.shared.missions.packers.conditions.FormattableField — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.FormattableField.formatterID (Runtime property descriptor)
- gui.shared.missions.packers.conditions.FormattableField — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.conditions.MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.MissionsBonusConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PlainTextFormatter — DECLARES_METHOD → gui.shared.missions.packers.conditions.PlainTextFormatter.getPlainTextFromFormattedField (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PlainTextFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.PostBattleConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.PostBattleConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.PostBattleConditionPacker.getPlayBattleCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.PostBattleConditionPacker.packDefaultCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PostBattleConditionPacker — INHERITS → gui.shared.missions.packers.conditions.UIConditionPacker (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedConditionModelPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreFormattedCondition._asdict (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreFormattedCondition._make (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreFormattedCondition._replace (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.conditionData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.current (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.descrData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.earned (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.iconKey (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.progressData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.progressID (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.progressType (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.sortKey (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.titleData (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — DECLARES_PROPERTY → gui.shared.missions.packers.conditions.PreFormattedCondition.total (Runtime property descriptor)
- gui.shared.missions.packers.conditions.PreFormattedCondition — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel._initialize (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getCurrent (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getDescrData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getEarned (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getProgressType (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getSortKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getTitleData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.getTotal (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setCurrent (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setDescrData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setEarned (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setIconKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setProgressType (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setSortKey (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setTitleData (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — DECLARES_METHOD → gui.shared.missions.packers.conditions.PreformattedConditionModel.setTotal (Runtime class dictionary)
- gui.shared.missions.packers.conditions.PreformattedConditionModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- gui.shared.missions.packers.conditions.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._convertConditionIntoPreFormattedCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._packConditions (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._travers (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._traversCondition (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionGroup (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker._traversConditionItemsList (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — DECLARES_METHOD → gui.shared.missions.packers.conditions.UIConditionPacker.pack (Runtime class dictionary)
- gui.shared.missions.packers.conditions.UIConditionPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.missions.packers.conditions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.missions.packers.conditions — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → gui.server_events.cond_formatters.postbattle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → gui.server_events.cond_formatters.prebattle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → gui.server_events.cond_formatters.vehicle (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.missions.packers.conditions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:28Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 82 relationships.
