# gui.game_control.badges_controller runtime API

- Module: gui.game_control.badges_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:17Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### gui.game_control.badges_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AcyclicNotifier", 
    "BadgesController", 
    "BadgesSelector", 
    "Event", 
    "GLOBAL_FLAG", 
    "IBadgesController", 
    "IItemsCache", 
    "Notifiable", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "getTutorialGlobalStorage", 
    "typing", 
    "viewvalues"
  ]
}

### gui.game_control.badges_controller.AcyclicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onNotification"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.SimpleNotifier"
  ]
}

### gui.game_control.badges_controller.AcyclicNotifier._onNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.AcyclicNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BadgesController__badgesProcessing", 
    "_BadgesController__clear", 
    "_BadgesController__getTimer", 
    "_BadgesController__initCurrentBadges", 
    "_BadgesController__itemsCache", 
    "_BadgesController__selectOnClient", 
    "_BadgesController__selectOnServer", 
    "_BadgesController__timerUpdate", 
    "_BadgesController__updateBadges", 
    "fini", 
    "getPrefix", 
    "getSuffix", 
    "init", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IBadgesController", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### gui.game_control.badges_controller.BadgesController._BadgesController__badgesProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__getTimer

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__initCurrentBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__selectOnClient

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__selectOnServer

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController._BadgesController__updateBadges

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.getPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.getSuffix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesController.select

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/badges_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_getMessagePrefix", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.game_control.badges_controller.BadgesSelector._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesSelector._getMessagePrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.BadgesSelector._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.BadgesSelector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.GLOBAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.badges_controller.IBadgesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getPrefix", 
    "getSuffix", 
    "onUpdated", 
    "select"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.badges_controller.IBadgesController.getPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.IBadgesController.getSuffix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IBadgesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.IBadgesController.select

- Kind: method
- Signature: (self, badges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IBadgesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.IItemsCache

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

### gui.game_control.badges_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

### gui.game_control.badges_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IItemsCache", 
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

### gui.game_control.badges_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IItemsCache", 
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

### gui.game_control.badges_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

### gui.game_control.badges_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IItemsCache", 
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

### gui.game_control.badges_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.IItemsCache", 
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

### gui.game_control.badges_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.badges_controller.IItemsCache"
}

### gui.game_control.badges_controller.Notifiable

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

### gui.game_control.badges_controller.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.Notifiable", 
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

### gui.game_control.badges_controller.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.Notifiable", 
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

### gui.game_control.badges_controller.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.Notifiable", 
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

### gui.game_control.badges_controller.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.Notifiable", 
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

### gui.game_control.badges_controller.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.badges_controller.Notifiable", 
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

### gui.game_control.badges_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.g_clientUpdateManager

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

### gui.game_control.badges_controller.getTutorialGlobalStorage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tutorial_helper.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.badges_controller.viewvalues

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
    "first_line": 296, 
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

- gui.game_control.badges_controller.AcyclicNotifier — DECLARES_METHOD → gui.game_control.badges_controller.AcyclicNotifier._onNotification (Runtime class dictionary)
- gui.game_control.badges_controller.AcyclicNotifier — INHERITS → gui.shared.utils.scheduled_notifications.SimpleNotifier (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__badgesProcessing (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__clear (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__getTimer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__initCurrentBadges (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__selectOnClient (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__selectOnServer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__timerUpdate (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController._BadgesController__updateBadges (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.fini (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.getPrefix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.getSuffix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.init (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.onAvatarBecomePlayer (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.onDisconnected (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — DECLARES_METHOD → gui.game_control.badges_controller.BadgesController.select (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesController — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesController — INHERITS → skeletons.gui.game_control.IBadgesController (Runtime class __bases__)
- gui.game_control.badges_controller.BadgesSelector — DECLARES_METHOD → gui.game_control.badges_controller.BadgesSelector._errorHandler (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector — DECLARES_METHOD → gui.game_control.badges_controller.BadgesSelector._getMessagePrefix (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector — DECLARES_METHOD → gui.game_control.badges_controller.BadgesSelector._request (Runtime class dictionary)
- gui.game_control.badges_controller.BadgesSelector — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.game_control.badges_controller.GLOBAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.badges_controller.IBadgesController — DECLARES_METHOD → gui.game_control.badges_controller.IBadgesController.getPrefix (Runtime class dictionary)
- gui.game_control.badges_controller.IBadgesController — DECLARES_METHOD → gui.game_control.badges_controller.IBadgesController.getSuffix (Runtime class dictionary)
- gui.game_control.badges_controller.IBadgesController — DECLARES_METHOD → gui.game_control.badges_controller.IBadgesController.select (Runtime class dictionary)
- gui.game_control.badges_controller.IBadgesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.badges_controller.IItemsCache — DECLARES_METHOD → gui.game_control.badges_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache — DECLARES_METHOD → gui.game_control.badges_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache — DECLARES_METHOD → gui.game_control.badges_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache — DECLARES_METHOD → gui.game_control.badges_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.badges_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.badges_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.badges_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.badges_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.badges_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.badges_controller.Notifiable — DECLARES_METHOD → gui.game_control.badges_controller.Notifiable.addNotificator (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable — DECLARES_METHOD → gui.game_control.badges_controller.Notifiable.addNotificators (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable — DECLARES_METHOD → gui.game_control.badges_controller.Notifiable.clearNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable — DECLARES_METHOD → gui.game_control.badges_controller.Notifiable.startNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable — DECLARES_METHOD → gui.game_control.badges_controller.Notifiable.stopNotification (Runtime class dictionary)
- gui.game_control.badges_controller.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.badges_controller — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.badges_controller — IMPORTS → Event (Runtime module namespace reference)
- gui.game_control.badges_controller — IMPORTS → constants (Runtime module namespace reference)
- gui.game_control.badges_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.badges_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.badges_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:17Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 49 relationships.
