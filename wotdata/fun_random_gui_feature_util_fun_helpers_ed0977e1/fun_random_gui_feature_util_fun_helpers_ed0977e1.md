# fun_random.gui.feature.util.fun_helpers runtime API

- Module: fun_random.gui.feature.util.fun_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:08Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.util.fun_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_COUNTER_ID", 
    "FEP_PROGRESSION_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID", 
    "FEP_PROGRESSION_UNLIMITED_COUNTER_ID", 
    "FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IFunRandomController", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_normalizeIntervals", 
    "absolute_import", 
    "canSelectFunRandomPrbEntity", 
    "dependency", 
    "getIdByTrigger", 
    "getProgressionInfoByExecutor", 
    "getProgressionNameByTrigger", 
    "getVehicleComparisonKey", 
    "isFunProgressionCounter", 
    "isFunProgressionTrigger", 
    "isFunProgressionUnlimitedTrigger", 
    "mergeIntervals", 
    "notifyCaller", 
    "typing", 
    "viewitems"
  ]
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_ALT_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_COUNTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.FEP_PROGRESSION_UNLIMITED_TRIGGER_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "IFunHiddenVehicles", 
    "IFunNotifications", 
    "IFunProgressions", 
    "IFunSubModesHolder", 
    "IFunSubModesInfo", 
    "IFunSubSystem", 
    "IFunSubscription", 
    "getConfigurationModel", 
    "getSettings", 
    "hiddenVehicles", 
    "isEnabled", 
    "isFunRandomPrbActive", 
    "isOnlyFunRandomVehicle", 
    "notifications", 
    "progressions", 
    "selectFunRandomBattle", 
    "setDesiredSubModeID", 
    "subModesHolder", 
    "subModesInfo", 
    "subscription"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.util.fun_helpers.IFunRandomController"
}

### fun_random.gui.feature.util.fun_helpers._normalizeIntervals

- Kind: function
- Signature: (intervals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.canSelectFunRandomPrbEntity

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.getIdByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.getProgressionInfoByExecutor

- Kind: function
- Signature: (executorQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.getProgressionNameByTrigger

- Kind: function
- Signature: (triggerQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.getVehicleComparisonKey

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionCounter

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.isFunProgressionUnlimitedTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.mergeIntervals

- Kind: function
- Signature: (allPrimeTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.notifyCaller

- Kind: function
- Signature: (callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.util.fun_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.util.fun_helpers.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.util.fun_helpers.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.util.fun_helpers.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.util.fun_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.feature.util.fun_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:08Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 16 relationships.
