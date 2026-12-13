# advent_calendar.skeletons.game_controller runtime API

- Module: advent_calendar.skeletons.game_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:22Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### advent_calendar.skeletons.game_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IAdventCalendarController", 
    "IGameController", 
    "absolute_import", 
    "typing"
  ]
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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

### advent_calendar.skeletons.game_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.skeletons.game_controller.IAdventCalendarController"
}

### advent_calendar.skeletons.game_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.skeletons.game_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

### advent_calendar.skeletons.game_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.skeletons.game_controller.IGameController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.skeletons.game_controller.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.skeletons.game_controller.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.fini (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.init (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onConnected (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onDisconnected (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onLobbyInited (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — DECLARES_METHOD → advent_calendar.skeletons.game_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- advent_calendar.skeletons.game_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.skeletons.game_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:22Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 40 relationships.
