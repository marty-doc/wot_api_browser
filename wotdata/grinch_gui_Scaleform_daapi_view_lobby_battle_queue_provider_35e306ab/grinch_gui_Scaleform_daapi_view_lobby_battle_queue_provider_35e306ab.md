# grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider runtime API

- Module: grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:42Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "GrinchQueueProvider", 
    "IGrinchController", 
    "IItemsCache", 
    "QueueProvider", 
    "R", 
    "_HTMLTEMP_PLAYERSLABEL", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "makeHtmlString"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchQueueProvider__grinchCtrl", 
    "_GrinchQueueProvider__itemsCache", 
    "_createCommonPlayerString", 
    "_isStartButtonDisplayed", 
    "getLayoutStr", 
    "getTankIcon", 
    "getTitle", 
    "processQueueInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._createCommonPlayerString

- Kind: method
- Signature: (self, playerCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._isStartButtonDisplayed

- Kind: method
- Signature: (vClasses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vClasses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getLayoutStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTankIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTitle

- Kind: method
- Signature: (self, guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/lobby/battle_queue_provider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache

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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache", 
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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache", 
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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache", 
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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache", 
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

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_doRequestQueueInfo", 
    "_getRequestQueueInfoParams", 
    "additionalInfo", 
    "forceStart", 
    "getAdditionalParams", 
    "getIconPath", 
    "getLayoutStr", 
    "getQueueType", 
    "getTankIcon", 
    "getTankInfoLabel", 
    "getTankName", 
    "getTitle", 
    "needAdditionalInfo", 
    "processQueueInfo", 
    "requestQueueInfo", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._doRequestQueueInfo

- Kind: method
- Signature: (self, currPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._getRequestQueueInfoParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.additionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.forceStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getAdditionalParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getIconPath

- Kind: method
- Signature: (self, iconlabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iconlabel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getLayoutStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankInfoLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankName

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTitle

- Kind: method
- Signature: (self, guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.needAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.processQueueInfo

- Kind: method
- Signature: (self, qInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.requestQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/battle_queue/battle_queue.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider._HTMLTEMP_PLAYERSLABEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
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

- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._createCommonPlayerString (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider._isStartButtonDisplayed (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getLayoutStr (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTankIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.getTitle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider.processQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.GrinchQueueProvider — INHERITS → gui.Scaleform.daapi.view.lobby.battle_queue.battle_queue.QueueProvider (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getEndDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.getStartDate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isAvailable (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.isFrozen (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.fini (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.update (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.items (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache.waitForSync (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._doRequestQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider._getRequestQueueInfoParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.additionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.forceStart (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getAdditionalParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getIconPath (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getLayoutStr (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getQueueType (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankIcon (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankInfoLabel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTankName (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.getTitle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.needAdditionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.processQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.requestQueueInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider.QueueProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → constants (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.lobby.battle_queue_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:42Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 48 relationships.
