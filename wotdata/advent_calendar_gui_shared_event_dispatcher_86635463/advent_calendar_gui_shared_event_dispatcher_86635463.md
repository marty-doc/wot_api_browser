# advent_calendar.gui.shared.event_dispatcher runtime API

- Module: advent_calendar.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:21Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### advent_calendar.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AsyncReturn", 
    "DialogButtons", 
    "FullScreenDialogWindowWrapper", 
    "IAdventCalendarController", 
    "WindowLayer", 
    "_logger", 
    "absolute_import", 
    "collectCalendarWindow", 
    "collectPurchaseDialogView", 
    "collectRewardWindow", 
    "dependency", 
    "dialogs", 
    "getCalendarWindowType", 
    "logging", 
    "showAdventCalendarIntroWindow", 
    "showAdventCalendarMainWindow", 
    "showPurchaseDialogWindow", 
    "showRewardWindow", 
    "wg_async", 
    "wg_await"
  ]
}

### advent_calendar.gui.shared.event_dispatcher.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### advent_calendar.gui.shared.event_dispatcher.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController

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

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Kind: method
- Signature: (self, dayID, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.completedAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getCurrentDayNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getCurrentTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenQuestName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenTimeUI

- Kind: method
- Signature: (self, doorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenTokenName

- Kind: method
- Signature: (self, day)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getQuestByDayId

- Kind: method
- Signature: (self, dayId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getRewardsLootBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailableAndActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailableAndPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isDoorOpened

- Kind: method
- Signature: (self, dayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isFirstEventDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isInActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isInPostActivePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.lootBoxesTooltipConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.postEventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.postEventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.progressionQuestMayBeCompleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.progressionRewardQuestsOrdered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.startDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController"
}

### advent_calendar.gui.shared.event_dispatcher.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.shared.event_dispatcher._logger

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

### advent_calendar.gui.shared.event_dispatcher.collectCalendarWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.collectPurchaseDialogView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.collectRewardWindow

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.getCalendarWindowType

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.showAdventCalendarIntroWindow

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.showAdventCalendarMainWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.showPurchaseDialogWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.showRewardWindow

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advent_calendar.gui.shared.event_dispatcher.wg_await

- Kind: function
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

- advent_calendar.gui.shared.event_dispatcher.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- advent_calendar.gui.shared.event_dispatcher.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_METHOD → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — DECLARES_PROPERTY → advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.shared.event_dispatcher.IAdventCalendarController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.shared.event_dispatcher.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.shared.event_dispatcher — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- advent_calendar.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.shared.event_dispatcher — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:21Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 41 relationships.
