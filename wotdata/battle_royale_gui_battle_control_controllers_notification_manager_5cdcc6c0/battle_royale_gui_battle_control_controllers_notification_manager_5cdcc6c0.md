# battle_royale.gui.battle_control.controllers.notification_manager runtime API

- Module: battle_royale.gui.battle_control.controllers.notification_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:01Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.notification_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DeleteMsgTypeMapping", 
    "Event", 
    "INotificationHandler", 
    "INotificationManagerListener", 
    "IntEnum", 
    "InvalidMessageTypeRange", 
    "MessageType", 
    "NotificationManager", 
    "RespawnHandler", 
    "RespawnMessage", 
    "UpgradeHandler", 
    "absolute_import", 
    "allMessageTypes", 
    "logger", 
    "logging", 
    "round_py2_style_int", 
    "typing"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "checkOtherHandlers", 
    "tryToProceed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.checkOtherHandlers

- Kind: method
- Signature: (self, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.tryToProceed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addNotificationManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener.addNotificationManager

- Kind: method
- Signature: (self, notificationManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.MessageType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allyInBattleMsg", 
    "allyRespawnedMessage", 
    "pickUpSphereMsg", 
    "respActivatedMsg", 
    "respFinishedMsg", 
    "respNotAvailableMsg", 
    "respNotAvailableSoonMsg", 
    "stayInCoverMsg", 
    "vehicleDeadMsg"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "addRespawnMessage", 
    "addRespawnPanel", 
    "addUpgradePanelHandler", 
    "clearQueue", 
    "fini", 
    "handlersList", 
    "onHandlerRealised", 
    "setCurrentHandler", 
    "setUpgradeVisibility", 
    "update", 
    "updateHandlersDependencies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnPanel

- Kind: method
- Signature: (self, panel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addUpgradePanelHandler

- Kind: method
- Signature: (self, handlerMethod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handlerMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.clearQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.handlersList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager"
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.onHandlerRealised

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setCurrentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setUpgradeVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.updateHandlersDependencies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "RESPAWN_ADDITIONAL_DELAY", 
    "RESPAWN_FAST_SHOW_TIME", 
    "_RespawnHandler__deleteMessageFromQueue", 
    "_RespawnHandler__getValidMessage", 
    "_RespawnHandler__upgradeHideTimeout", 
    "addMessage", 
    "addMessageToQueues", 
    "checkOtherHandlers", 
    "clearAll", 
    "hasMessage", 
    "onMessageHide", 
    "send", 
    "tryToProceed", 
    "update", 
    "updateQueues"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__deleteMessageFromQueue

- Kind: method
- Signature: (queue, deleteMsgTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queue", 
      "deleteMsgTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__getValidMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__upgradeHideTimeout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessageToQueues

- Kind: method
- Signature: (self, newMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.checkOtherHandlers

- Kind: method
- Signature: (self, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.clearAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.hasMessage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler"
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.onMessageHide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.send

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.tryToProceed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.updateQueues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RespawnMessage__hide", 
    "_RespawnMessage__onDelayFinished", 
    "_RespawnMessage__setMsgCallback", 
    "_RespawnMessage__startDelayTimer", 
    "_RespawnMessage__startPostDelayTimer", 
    "_RespawnMessage__stopByCallback", 
    "_RespawnMessage__tick", 
    "_calculate", 
    "sendMessage", 
    "setHideCallback", 
    "stop", 
    "timeLeft", 
    "updateTime"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__onDelayFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__setMsgCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startDelayTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startPostDelayTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__stopByCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._calculate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.sendMessage

- Kind: method
- Signature: (self, panel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "panel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.setHideCallback

- Kind: method
- Signature: (self, hideCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skipPostDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage"
}

### battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.updateTime

- Kind: method
- Signature: (self, newTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isUpgradeVisible", 
    "setState", 
    "tryToProceed", 
    "update"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler"
  ]
}

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.isUpgradeVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler"
}

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.setState

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.tryToProceed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/notification_manager.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.notification_manager.logger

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

### battle_royale.gui.battle_control.controllers.notification_manager.round_py2_style_int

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
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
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

- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.Event — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.Event.clear (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.checkOtherHandlers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener.addNotificationManager (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.INotificationManagerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.MessageType — INHERITS → enum.IntEnum (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addRespawnPanel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.addUpgradePanelHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.clearQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.fini (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.onHandlerRealised (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setCurrentHandler (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.setUpgradeVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.updateHandlersDependencies (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager.handlersList (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.NotificationManager — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__deleteMessageFromQueue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__getValidMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.addMessageToQueues (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.checkOtherHandlers (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.clearAll (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.onMessageHide (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.send (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.updateQueues (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler._RespawnHandler__upgradeHideTimeout (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler.hasMessage (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnHandler — INHERITS → battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__hide (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__onDelayFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__setMsgCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startDelayTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__startPostDelayTimer (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__stopByCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._RespawnMessage__tick (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage._calculate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.sendMessage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.setHideCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.updateTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage.timeLeft (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.RespawnMessage — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.tryToProceed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.update (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler.isUpgradeVisible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.notification_manager.UpgradeHandler — INHERITS → battle_royale.gui.battle_control.controllers.notification_manager.INotificationHandler (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.notification_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.notification_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.notification_manager — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.notification_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:01Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 66 relationships.
