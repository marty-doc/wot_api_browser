# advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:11Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CurrentToyInfo", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "IAdventCalendarController", 
    "LootBoxHelper", 
    "LootBoxInfo", 
    "ToyTypes", 
    "_HO_TOY_BONUS", 
    "_STYLE_3D_BONUS", 
    "_VEHICLES_TIER_THRESHOLD", 
    "_getBonusType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "extractCustomizationBonus", 
    "extractVehicleBonus", 
    "getLootBoxInfo", 
    "int2roman", 
    "isHighTierBonusVehicle", 
    "logging", 
    "namedtuple", 
    "parseHORewards", 
    "processProbabilityBonuses", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.GUARANTEED_REWARD_GROUP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dayID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "day"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dayID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "openedDoorsAmount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "advent_calendar/scripts/client/advent_calendar/skeletons/game_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LootBoxHelper__parseAllOfSection", 
    "_LootBoxHelper__parseOneOfSection", 
    "_LootBoxHelper__parseRawData", 
    "_LootBoxHelper__parseSlotSection", 
    "_plainSlots", 
    "getLootBoxBonuses"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData

- Kind: method
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._plainSlots

- Kind: method
- Signature: (slots, convertToNyRandom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slots", 
      "convertToNyRandom"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper.getLootBoxBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "convertToNyRandom"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LootBoxInfo(id, name, category, bonuses)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "category", 
    "id", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LootBoxInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LootBoxInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.ToyTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._HO_TOY_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._STYLE_3D_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._VEHICLES_TIER_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._getBonusType

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.extractCustomizationBonus

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.extractVehicleBonus

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.getLootBoxInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.isHighTierBonusVehicle

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.parseHORewards

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/loot_box_helper.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.processProbabilityBonuses

- Kind: function
- Signature: (probabilityGroups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "probabilityGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/loot_box_helper.py", 
    "first_line": 49, 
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

- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo.getToyObject (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper._plainSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper.getLootBoxBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxHelper — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._asdict (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._make (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo._replace (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.bonuses (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.category (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.id (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo.name (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.LootBoxInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper.ToyTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper — IMPORTS → logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.loot_box_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:11Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 50 relationships.
