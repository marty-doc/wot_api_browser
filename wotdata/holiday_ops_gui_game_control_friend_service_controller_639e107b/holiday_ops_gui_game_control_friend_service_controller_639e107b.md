# holiday_ops.gui.game_control.friend_service_controller runtime API

- Module: holiday_ops.gui.game_control.friend_service_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:48Z
- Symbols: 233
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.friend_service_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BestFriendFields", 
    "BestFriendStatus", 
    "BestFriendsDataKeys", 
    "CONFIG_NAME", 
    "CONST_CONTAINER", 
    "DeleteBestFriendCtx", 
    "Event", 
    "FriendHangarDataKeys", 
    "FriendListCtx", 
    "FriendListDataKeys", 
    "FriendServiceController", 
    "FriendStateCtx", 
    "FriendsDataKeys", 
    "GatherFriendsResourcesCtx", 
    "GeneralConsts", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsSysMessages", 
    "IFriendServiceController", 
    "IGlobalListener", 
    "ILobbyContext", 
    "IWebController", 
    "MessengerStorageDescriptor", 
    "NotificationPriorityLevel", 
    "OrderedDict", 
    "PutBestFriendCtx", 
    "R", 
    "SystemMessages", 
    "UsersStorage", 
    "_STATE_TRANSITION_SYS_MESSAGES", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "copy", 
    "dependency", 
    "getHOGeneralConfig", 
    "getHOResourceCollectingConfig", 
    "itervalues", 
    "logging", 
    "time_utils", 
    "typing", 
    "wg_async"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.BestFriendFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "friendID", 
    "friendName", 
    "isExtra", 
    "resourceCount", 
    "state", 
    "viewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.BestFriendStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "allCollected", 
    "error", 
    "friend", 
    "noFriends"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.BestFriendsDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IS_REMOVED", 
    "RESOURCES_COOLDOWN", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/contexts.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendHangarDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ATM_LEVEL", 
    "ATM_POINTS", 
    "CUSTOMIZATION_OBJECTS", 
    "HANGAR_NAME", 
    "RESOURCES", 
    "RESOURCES_COOLDOWN", 
    "TOKENS", 
    "TOY_SLOTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.FriendListCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._FriendServiceCtx"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.FriendListCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendListCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/contexts.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendListDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BEST_FRIENDS_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_FriendServiceController__clear", 
    "_FriendServiceController__clearFriendList", 
    "_FriendServiceController__doLeaveFriendHangar", 
    "_FriendServiceController__lobbyContext", 
    "_FriendServiceController__onServerSettingsChange", 
    "_FriendServiceController__showErrorSystemMessage", 
    "_FriendServiceController__showFriendsUnavailableSystemMessage", 
    "_FriendServiceController__showSwitchOffSystemMessage", 
    "_FriendServiceController__updateBestFriends", 
    "_FriendServiceController__updateFriendHangarState", 
    "_FriendServiceController__updateFriends", 
    "_FriendServiceController__updateSpaID", 
    "_FriendServiceController__updateState", 
    "_FriendServiceController__webController", 
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "fini", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "preLeaveFriendHangar", 
    "updateFriendList", 
    "usersStorage"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IFriendServiceController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clearFriendList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__doLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showErrorSystemMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showFriendsUnavailableSystemMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showSwitchOffSystemMessage

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateBestFriends

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriendHangarState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriends

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateSpaID

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.addBestFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.collectFriendResources

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.deleteBestFriend

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/friend_service_controller.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/contexts.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.FriendsDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ATM_LEVEL", 
    "ATM_POINTS", 
    "HANGAR_NAME", 
    "HANGAR_VISITS", 
    "HANGAR_VISITS_BY_FRIEND", 
    "NAME", 
    "RESOURCES_GATHERED_BY_FRIEND", 
    "SPA_ID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/contexts.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.GeneralConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keyName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isShop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "group", 
      "switch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HolidayOpsSysMessages(keyText, priority, type)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "keyText", 
    "priority", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages", 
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

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HolidayOpsSysMessages object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages", 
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

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HolidayOpsSysMessages object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages", 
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

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.keyText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

### holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController"
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener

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

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener", 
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

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener", 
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

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener", 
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

### holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IGlobalListener", 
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

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController"
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.friend_service_controller.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.friends_service.contexts._SpaIdCtx"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/friends_service/contexts.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.friend_service_controller.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller._logger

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

### holiday_ops.gui.game_control.friend_service_controller.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.adisp_process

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

### holiday_ops.gui.game_control.friend_service_controller.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.friend_service_controller.getHOGeneralConfig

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

### holiday_ops.gui.game_control.friend_service_controller.getHOResourceCollectingConfig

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

### holiday_ops.gui.game_control.friend_service_controller.itervalues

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
    "first_line": 328, 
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

- holiday_ops.gui.game_control.friend_service_controller.BestFriendFields — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.BestFriendStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.BestFriendsDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.ALL (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getIterator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER.hasValue (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.DeleteBestFriendCtx — INHERITS → gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendHangarDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendListCtx — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendListCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendListCtx — INHERITS → gui.wgcg.friends_service.contexts._FriendServiceCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendListDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__clearFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__doLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showErrorSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showFriendsUnavailableSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__showSwitchOffSystemMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateBestFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateSpaID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController._FriendServiceController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.FriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendServiceController — INHERITS → holiday_ops.skeletons.game_control.IFriendServiceController (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.FriendStateCtx — INHERITS → gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.FriendsDataKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.GatherFriendsResourcesCtx — INHERITS → gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.GeneralConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._asdict (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._make (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages._replace (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.keyText (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.priority (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages.type (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.HolidayOpsSysMessages — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.addListener (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.changeState (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getAccountProfile (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanCommonData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDbID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getClanDossier (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getLimits (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getStateID (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.getWebRequester (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.init (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.invalidate (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.isAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.isLoggedOn (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.login (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.onStateUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.removeListener (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.requestUsers (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.resyncLogin (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.sendRequest (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.start (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.stop (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — DECLARES_PROPERTY → holiday_ops.gui.game_control.friend_service_controller.IWebController.isStarted (Runtime property descriptor)
- holiday_ops.gui.game_control.friend_service_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor.get (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.copy (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.fromkeys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.items (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iteritems (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.iterkeys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.itervalues (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.keys (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.move_to_end (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.pop (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.popitem (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.setdefault (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.update (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.OrderedDict.values (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx.getRequestType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.PutBestFriendCtx — INHERITS → gui.wgcg.friends_service.contexts._SpaIdCtx (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getCachedData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage._getServerRevKey (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage._setCachedData (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addEmptyGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.addUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.all (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.clearBreakers (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getCount (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getEmptyGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getGroupsDict (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getOpenedGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.getUserGuiType (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isClanMember (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupEmpty (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.isGroupExists (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.markAsBreaker (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.reduce (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeTags (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.removeUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setClanMembersList (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setOpenedGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.setUser (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — DECLARES_METHOD → holiday_ops.gui.game_control.friend_service_controller.UsersStorage.switch (Runtime class dictionary)
- holiday_ops.gui.game_control.friend_service_controller.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- holiday_ops.gui.game_control.friend_service_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.friend_service_controller — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:48Z | runtime_introspection | Read-only REPL inventory: 233 symbols and 239 relationships.
