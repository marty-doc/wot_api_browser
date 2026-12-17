# gameplay.delegator runtime API

- Module: gameplay.delegator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:42Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gameplay.delegator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseStateObserver", 
    "BigWorld", 
    "BlockingStateMixin", 
    "DisconnectReason", 
    "GameplayLogic", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "ILoginManager", 
    "OneshotStateIdsObserver", 
    "PlayerEventID", 
    "StateMachine", 
    "StringEvent", 
    "absolute_import", 
    "dependency", 
    "listeners"
  ]
}

### gameplay.delegator.BaseStateObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BaseStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BaseStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BaseStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BaseStateObserver", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "stateEntered", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Blocker", 
    "addEnterBlocker", 
    "addExitBlocker", 
    "blockerClearLifetimeStateID", 
    "clearBlockers", 
    "enterBlockersSatisfied", 
    "exitBlockersSatisfied", 
    "waitEnterBlockersSatisfied", 
    "waitExitBlockersSatisfied"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.BlockingStateMixin.addEnterBlocker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/blockers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin.addExitBlocker

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/blockers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin.blockerClearLifetimeStateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.BlockingStateMixin"
}

### gameplay.delegator.BlockingStateMixin.clearBlockers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/blockers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin.enterBlockersSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/blockers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin.exitBlockersSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/blockers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.BlockingStateMixin.waitEnterBlockersSatisfied

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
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

### gameplay.delegator.BlockingStateMixin.waitExitBlockersSatisfied

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.BlockingStateMixin", 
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

### gameplay.delegator.DisconnectReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.GameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_GameplayLogic__adaptor", 
    "_GameplayLogic__machine", 
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "connectionMgr", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "loginMgr", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "skeletons.gameplay.IGameplayLogic"
  ]
}

### gameplay.delegator.GameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gameplay.delegator.GameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.GameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.GameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gameplay/delegator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.IConnectionManager"
}

### gameplay.delegator.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameplayStateIDs", 
      "observerLifetimeObj", 
      "enterFn", 
      "exitFn"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateID", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gameplay.delegator.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.IGameplayLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gameplay.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loginStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "email", 
      "password", 
      "serverName", 
      "isSocialToken2Login", 
      "rememberUser"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "login", 
      "token2", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "socialNetworkName", 
      "serverName", 
      "rememberUser", 
      "isRegistration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.ILoginManager"
}

### gameplay.delegator.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.ILoginManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/login_manager.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.OneshotStateIdsObserver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_tryDisconnect", 
    "clear", 
    "onEnterState", 
    "onExitState"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.StateIdsObserver"
  ]
}

### gameplay.delegator.OneshotStateIdsObserver._tryDisconnect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceRemove"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gameplay.delegator.OneshotStateIdsObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.OneshotStateIdsObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.OneshotStateIdsObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.OneshotStateIdsObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/observers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.PlayerEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gameplay.delegator.StateMachine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.delegator.StateMachine._StateMachine__acollect

- Kind: method
- Signature: (self, state, root, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "root", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__collect

- Kind: method
- Signature: (self, transition, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__dcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__enter

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__execute

- Kind: method
- Signature: (self, states, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "states", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__exit

- Kind: method
- Signature: (self, transitions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transitions"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__notify

- Kind: method
- Signature: (self, states, flag, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "states", 
      "flag", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__pcollect

- Kind: method
- Signature: (self, state, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__restore

- Kind: method
- Signature: (self, history, accumulation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "history", 
      "accumulation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__select

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._StateMachine__tick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine._process

- Kind: method
- Signature: (self, transitions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transitions", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.addState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.connect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.disconnect

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "observer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.getStateByID

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.isRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.isStateEntered

- Kind: method
- Signature: (self, stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.post

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.removeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doValidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StateMachine.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gameplay.delegator.StateMachine", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/machine.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gameplay.delegator.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gameplay.delegator.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.delegator.StringEvent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gameplay.delegator.BaseStateObserver — DECLARES_METHOD → gameplay.delegator.BaseStateObserver.clear (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver — DECLARES_METHOD → gameplay.delegator.BaseStateObserver.isObservingState (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver — DECLARES_METHOD → gameplay.delegator.BaseStateObserver.onEnterState (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver — DECLARES_METHOD → gameplay.delegator.BaseStateObserver.onExitState (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver — DECLARES_METHOD → gameplay.delegator.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gameplay.delegator.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.addEnterBlocker (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.addExitBlocker (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.clearBlockers (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.enterBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.exitBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.waitEnterBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_METHOD → gameplay.delegator.BlockingStateMixin.waitExitBlockersSatisfied (Runtime class dictionary)
- gameplay.delegator.BlockingStateMixin — DECLARES_PROPERTY → gameplay.delegator.BlockingStateMixin.blockerClearLifetimeStateID (Runtime property descriptor)
- gameplay.delegator.BlockingStateMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.DisconnectReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.addOneshotObserver (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.addStateObserver (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.goToLoginByError (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.goToLoginByKick (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.postStateEvent (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.quitFromGame (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.removeStateObserver (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.start (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.stop (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — DECLARES_METHOD → gameplay.delegator.GameplayLogic.tick (Runtime class dictionary)
- gameplay.delegator.GameplayLogic — INHERITS → skeletons.gameplay.IGameplayLogic (Runtime class __bases__)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.disconnect (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.initiateConnection (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.isConnected (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.isDisconnected (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.isStandalone (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.setLastLogin (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_METHOD → gameplay.delegator.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.areaID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.availableHosts (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.connectionMethod (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.databaseID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.lastLoginName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.loginName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.peripheryID (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.serverUserName (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — DECLARES_PROPERTY → gameplay.delegator.IConnectionManager.url (Runtime property descriptor)
- gameplay.delegator.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.start (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.stop (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — DECLARES_METHOD → gameplay.delegator.IGameplayLogic.tick (Runtime class dictionary)
- gameplay.delegator.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.clearPreferences (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.fini (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.getPreference (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.getWgcPublication (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.init (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.initiateLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.initiateRelogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.stopWgc (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_METHOD → gameplay.delegator.ILoginManager.writePreferences (Runtime class dictionary)
- gameplay.delegator.ILoginManager — DECLARES_PROPERTY → gameplay.delegator.ILoginManager.isWgcSteam (Runtime property descriptor)
- gameplay.delegator.ILoginManager — DECLARES_PROPERTY → gameplay.delegator.ILoginManager.servers (Runtime property descriptor)
- gameplay.delegator.ILoginManager — DECLARES_PROPERTY → gameplay.delegator.ILoginManager.wgcAvailable (Runtime property descriptor)
- gameplay.delegator.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.OneshotStateIdsObserver — DECLARES_METHOD → gameplay.delegator.OneshotStateIdsObserver._tryDisconnect (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver — DECLARES_METHOD → gameplay.delegator.OneshotStateIdsObserver.clear (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver — DECLARES_METHOD → gameplay.delegator.OneshotStateIdsObserver.onEnterState (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver — DECLARES_METHOD → gameplay.delegator.OneshotStateIdsObserver.onExitState (Runtime class dictionary)
- gameplay.delegator.OneshotStateIdsObserver — INHERITS → frameworks_common.state_machine.observers.StateIdsObserver (Runtime class __bases__)
- gameplay.delegator.PlayerEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__collect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__enter (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__execute (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__exit (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__notify (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__restore (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__select (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._StateMachine__tick (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine._process (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.addState (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.connect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.disconnect (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.getStateByID (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.isMachine (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.isRunning (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.isStateEntered (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.post (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.removeState (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.start (Runtime class dictionary)
- gameplay.delegator.StateMachine — DECLARES_METHOD → gameplay.delegator.StateMachine.stop (Runtime class dictionary)
- gameplay.delegator.StateMachine — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.delegator.StringEvent — DECLARES_PROPERTY → gameplay.delegator.StringEvent.token (Runtime property descriptor)
- gameplay.delegator.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gameplay.delegator — IMPORTS → BigWorld (Runtime module namespace reference)
- gameplay.delegator — IMPORTS → gameplay.listeners (Runtime module namespace reference)
- gameplay.delegator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:42Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 128 relationships.
