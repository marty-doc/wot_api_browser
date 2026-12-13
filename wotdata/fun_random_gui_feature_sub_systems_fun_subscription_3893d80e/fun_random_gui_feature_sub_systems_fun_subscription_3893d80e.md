# fun_random.gui.feature.sub_systems.fun_subscription runtime API

- Module: fun_random.gui.feature.sub_systems.fun_subscription
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:08Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.sub_systems.fun_subscription

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventBridge", 
    "FunEventScope", 
    "FunEventType", 
    "FunSubscription", 
    "IFunRandomController", 
    "SuspendedEvent", 
    "SuspendedEventManager", 
    "absolute_import", 
    "events", 
    "g_funEventBus", 
    "typing"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.EventBridge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBridge__event", 
    "_EventBridge__scope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FunSubscription__addSubModesListener", 
    "addListener", 
    "clear", 
    "fini", 
    "handleEvent", 
    "removeListener", 
    "resume", 
    "startCoreNotifications", 
    "suspend"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFunSubscription"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription._FunSubscription__addSubModesListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.handleEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.startCoreNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController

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

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getConfigurationModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.hiddenVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isFunRandomPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isOnlyFunRandomVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.notifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.progressions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.selectFunRandomBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.setDesiredSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesHolder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subscription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SuspendedEvent__manager", 
    "clear"
  ], 
  "bases": [
    "Event.Event"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SuspendedEventManager__isSuspended", 
    "_SuspendedEventManager__suspendedEvents", 
    "clear", 
    "isSuspended", 
    "resume", 
    "suspend", 
    "suspendEvent"
  ], 
  "bases": [
    "Event.EventManager"
  ]
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

### fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspendEvent

- Kind: method
- Signature: (self, e, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.sub_systems.fun_subscription.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.EventBridge — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventScope — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunEventType — INHERITS → enum.IntEnum (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription._FunSubscription__addSubModesListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.addListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.fini (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.handleEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.removeListener (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.resume (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.startCoreNotifications (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription.suspend (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.FunSubscription — INHERITS → skeletons.gui.game_control.IFunSubscription (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getConfigurationModel (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.getSettings (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isEnabled (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isFunRandomPrbActive (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.isOnlyFunRandomVehicle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.setDesiredSubModeID (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.hiddenVehicles (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.notifications (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.progressions (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesHolder (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subModesInfo (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — DECLARES_PROPERTY → fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController.subscription (Runtime property descriptor)
- fun_random.gui.feature.sub_systems.fun_subscription.IFunRandomController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.isSuspended (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.resume (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspend (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager.suspendEvent (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEventManager — INHERITS → Event.EventManager (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent — DECLARES_METHOD → fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent.clear (Runtime class dictionary)
- fun_random.gui.feature.sub_systems.fun_subscription.SuspendedEvent — INHERITS → Event.Event (Runtime class __bases__)
- fun_random.gui.feature.sub_systems.fun_subscription — IMPORTS → gui.shared.events (Runtime module namespace reference)
- fun_random.gui.feature.sub_systems.fun_subscription — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:08Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
