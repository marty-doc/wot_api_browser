# gui.game_control.clan_lock_controller runtime API

- Module: gui.game_control.clan_lock_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:23Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.game_control.clan_lock_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CLAN_LOCK", 
    "ClanLockController", 
    "Event", 
    "IClanLockController", 
    "IItemsCache", 
    "Notifiable", 
    "PeriodicNotifier", 
    "_UPDATE_LOCKS_PERIOD", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "iteritems"
  ]
}

### gui.game_control.clan_lock_controller.CLAN_LOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.clan_lock_controller.ClanLockController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClanLockController__notificationStartStop", 
    "_ClanLockController__stop", 
    "_ClanLockController__updateGlobalLocks", 
    "_ClanLockController__updateVehicleLocks", 
    "fini", 
    "init", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IClanLockController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__notificationStartStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateGlobalLocks

- Kind: method
- Signature: (self, locks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateVehicleLocks

- Kind: method
- Signature: (self, locks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "locks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.ClanLockController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.ClanLockController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/clan_lock_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.IClanLockController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onClanLockUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.clan_lock_controller.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.game_control.clan_lock_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

### gui.game_control.clan_lock_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

### gui.game_control.clan_lock_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.clan_lock_controller.IItemsCache"
}

### gui.game_control.clan_lock_controller.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.clan_lock_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.game_control.clan_lock_controller.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.clan_lock_controller.PeriodicNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.clan_lock_controller._UPDATE_LOCKS_PERIOD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.clan_lock_controller.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.game_control.clan_lock_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__notificationStartStop (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__stop (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateGlobalLocks (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController._ClanLockController__updateVehicleLocks (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController.fini (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController.init (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — DECLARES_METHOD → gui.game_control.clan_lock_controller.ClanLockController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.clan_lock_controller.ClanLockController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.clan_lock_controller.ClanLockController — INHERITS → skeletons.gui.game_control.IClanLockController (Runtime class __bases__)
- gui.game_control.clan_lock_controller.IClanLockController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_METHOD → gui.game_control.clan_lock_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_METHOD → gui.game_control.clan_lock_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_METHOD → gui.game_control.clan_lock_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_METHOD → gui.game_control.clan_lock_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.clan_lock_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.clan_lock_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.clan_lock_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.clan_lock_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.clan_lock_controller.Notifiable — DECLARES_METHOD → gui.game_control.clan_lock_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable — DECLARES_METHOD → gui.game_control.clan_lock_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable — DECLARES_METHOD → gui.game_control.clan_lock_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable — DECLARES_METHOD → gui.game_control.clan_lock_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable — DECLARES_METHOD → gui.game_control.clan_lock_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.clan_lock_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.clan_lock_controller.PeriodicNotifier — DECLARES_METHOD → gui.game_control.clan_lock_controller.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.game_control.clan_lock_controller.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.game_control.clan_lock_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.clan_lock_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.clan_lock_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:23Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 31 relationships.
