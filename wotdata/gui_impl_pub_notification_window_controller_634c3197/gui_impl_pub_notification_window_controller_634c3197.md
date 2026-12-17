# gui.impl.pub.notification_window_controller runtime API

- Module: gui.impl.pub.notification_window_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:09Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.pub.notification_window_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "EventsHandler", 
    "IGlobalListener", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "LobbySimpleEvent", 
    "NotificationWindowController", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "WindowStatus", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "safeExecute", 
    "typing"
  ]
}

### gui.impl.pub.notification_window_controller.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.impl.pub.notification_window_controller.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getRestrictions", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.notification_window_controller.EventsHandler._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.EventsHandler._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.EventsHandler._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.EventsHandler._getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.EventsHandler._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.EventsHandler._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.EventsHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/events_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.pub.notification_window_controller.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.IGuiLoader"
}

### gui.impl.pub.notification_window_controller.INotificationWindowController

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

### gui.impl.pub.notification_window_controller.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

### gui.impl.pub.notification_window_controller.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController"
}

### gui.impl.pub.notification_window_controller.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.INotificationWindowController", 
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

### gui.impl.pub.notification_window_controller.LobbySimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.pub.notification_window_controller.NotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_NotificationWindowController__clearCallback", 
    "_NotificationWindowController__destroyCurrentWindow", 
    "_NotificationWindowController__discardNonPersistentCommands", 
    "_NotificationWindowController__gui", 
    "_NotificationWindowController__notifyWithPostponedQueueCount", 
    "_NotificationWindowController__onAccountShowGUI", 
    "_NotificationWindowController__onBattleResultsProcessed", 
    "_NotificationWindowController__onWaitingHidden", 
    "_NotificationWindowController__onWaitingShown", 
    "_NotificationWindowController__onWindowStatusChanged", 
    "_NotificationWindowController__overlappingWindowsPredicate", 
    "_NotificationWindowController__processNext", 
    "_NotificationWindowController__processNextCallback", 
    "_NotificationWindowController__removeSameInstance", 
    "_NotificationWindowController__tryProcess", 
    "_NotificationWindowController__updateEnabled", 
    "_getEvents", 
    "_getListeners", 
    "activeQueueLength", 
    "append", 
    "clear", 
    "fini", 
    "hasLock", 
    "hasWindow", 
    "init", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "onAvatarBecomePlayer", 
    "onDequeued", 
    "onDisconnected", 
    "onEnqueued", 
    "onLobbyInited", 
    "onPlayerStateChanged", 
    "onPrbEntitySwitched", 
    "onUnitFlagsChanged", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.impl.INotificationWindowController", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__clearCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__destroyCurrentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__discardNonPersistentCommands

- Kind: method
- Signature: (queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__notifyWithPostponedQueueCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onBattleResultsProcessed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingHidden

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingShown

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWindowStatusChanged

- Kind: method
- Signature: (self, uniqueID, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__overlappingWindowsPredicate

- Kind: method
- Signature: (window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNextCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__removeSameInstance

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__tryProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__updateEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onDequeued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onEnqueued

- Kind: method
- Signature: (self, queueType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onPlayerStateChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.onUnitFlagsChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController"
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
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
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.NotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.NotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_window_controller.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.pub.notification_window_controller.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.notification_window_controller.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.pub.notification_window_controller.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.pub.notification_window_controller._logger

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

### gui.impl.pub.notification_window_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.pub.notification_window_controller.safeExecute

- Kind: function
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 73, 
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

- gui.impl.pub.notification_window_controller.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._getCallbacks (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._getEvents (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._getListeners (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._getRestrictions (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._subscribe (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — DECLARES_METHOD → gui.impl.pub.notification_window_controller.EventsHandler._unsubscribe (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_METHOD → gui.impl.pub.notification_window_controller.IGuiLoader.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.append (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.clear (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.lock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.INotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.INotificationWindowController — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.LobbySimpleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__clearCallback (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__destroyCurrentWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__discardNonPersistentCommands (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__notifyWithPostponedQueueCount (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onAccountShowGUI (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onBattleResultsProcessed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingHidden (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWaitingShown (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__onWindowStatusChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__overlappingWindowsPredicate (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNext (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__processNextCallback (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__removeSameInstance (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__tryProcess (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._NotificationWindowController__updateEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._getEvents (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController._getListeners (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.append (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.clear (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.hasLock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.hasWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.isEnabled (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.isExecuting (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.lock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onDequeued (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onDisconnected (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onEnqueued (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onLobbyInited (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onPlayerStateChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.onUnitFlagsChanged (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.postponeActive (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_METHOD → gui.impl.pub.notification_window_controller.NotificationWindowController.unlock (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.NotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.NotificationWindowController — DECLARES_PROPERTY → gui.impl.pub.notification_window_controller.NotificationWindowController.postponedCount (Runtime property descriptor)
- gui.impl.pub.notification_window_controller.NotificationWindowController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.NotificationWindowController — INHERITS → skeletons.gui.impl.INotificationWindowController (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_window_controller.WindowNotificationCommand.execute (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_window_controller.WindowNotificationCommand.fini (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_window_controller.WindowNotificationCommand.getWindow (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand — DECLARES_METHOD → gui.impl.pub.notification_window_controller.WindowNotificationCommand.init (Runtime class dictionary)
- gui.impl.pub.notification_window_controller.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- gui.impl.pub.notification_window_controller.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.pub.notification_window_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.notification_window_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.pub.notification_window_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.pub.notification_window_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:09Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 99 relationships.
