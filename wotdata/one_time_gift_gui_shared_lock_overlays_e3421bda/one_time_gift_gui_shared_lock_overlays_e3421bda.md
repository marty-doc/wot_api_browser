# one_time_gift.gui.shared.lock_overlays runtime API

- Module: one_time_gift.gui.shared.lock_overlays
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:19Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### one_time_gift.gui.shared.lock_overlays

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EliteWindow", 
    "IAchievements20EarningController", 
    "INotificationWindowController", 
    "ISteamCompletionController", 
    "NotificationsLockedView", 
    "OTG_LOCK_SOURCE_NAME", 
    "_oneTimeGiftBlockEliteWindowsPredicate", 
    "absolute_import", 
    "areNotificationsLockedByOTG", 
    "dependency", 
    "g_messengerEvents", 
    "lockAchievementsEarning", 
    "lockEliteWindows", 
    "lockNotificationManager", 
    "lockSteamShade"
  ]
}

### one_time_gift.gui.shared.lock_overlays.EliteWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyNotificationWindow"
  ]
}

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController"
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController"
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.ISteamCompletionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_finalize", 
    "_onLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### one_time_gift.gui.shared.lock_overlays.OTG_LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.shared.lock_overlays._oneTimeGiftBlockEliteWindowsPredicate

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/shared/lock_overlays.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.shared.lock_overlays.areNotificationsLockedByOTG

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

### one_time_gift.gui.shared.lock_overlays.lockAchievementsEarning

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

### one_time_gift.gui.shared.lock_overlays.lockEliteWindows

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

### one_time_gift.gui.shared.lock_overlays.lockNotificationManager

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

### one_time_gift.gui.shared.lock_overlays.lockSteamShade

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift.gui.shared.lock_overlays.EliteWindow — INHERITS → gui.impl.pub.lobby_window.LobbyNotificationWindow (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.pause (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController.resume (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.IAchievements20EarningController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.append (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.clear (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasLock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.hasWindow (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.isExecuting (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.lock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponeActive (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.releasePostponed (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.unlock (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.INotificationWindowController.postponedCount (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — DECLARES_PROPERTY → one_time_gift.gui.shared.lock_overlays.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- one_time_gift.gui.shared.lock_overlays.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._finalize (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView — DECLARES_METHOD → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView._onLoading (Runtime class dictionary)
- one_time_gift.gui.shared.lock_overlays.NotificationsLockedView — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.lock_overlays — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:19Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 28 relationships.
