# gui.wgcg.subscriptions runtime API

- Module: gui.wgcg.subscriptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:25Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgcg.subscriptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IClanListener", 
    "ListenersCollection", 
    "WebListeners"
  ]
}

### gui.wgcg.subscriptions.IClanListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "onAccountAppsReceived", 
    "onAccountClanInfoReceived", 
    "onAccountClanProfileChanged", 
    "onAccountInvitesReceived", 
    "onAccountWebVitalInfoChanged", 
    "onClanAppStateChanged", 
    "onClanAppsCountReceived", 
    "onClanEnableChanged", 
    "onClanInfoReceived", 
    "onClanInvitesCountReceived", 
    "onClanInvitesStateChanged", 
    "onClanWebVitalInfoChanged", 
    "onMembersListChanged", 
    "onWgncNotificationReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgcg.subscriptions.IClanListener.onAccountAppsReceived

- Kind: method
- Signature: (self, applications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applications"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onAccountClanInfoReceived

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onAccountInvitesReceived

- Kind: method
- Signature: (self, invites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanAppStateChanged

- Kind: method
- Signature: (self, appId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appId", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanAppsCountReceived

- Kind: method
- Signature: (self, clanDbID, appsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "appsCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanInfoReceived

- Kind: method
- Signature: (self, clanDbID, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "clanInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanInvitesCountReceived

- Kind: method
- Signature: (self, clanDbID, invitesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "invitesCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanInvitesStateChanged

- Kind: method
- Signature: (self, inviteIds, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteIds", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onMembersListChanged

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.IClanListener.onWgncNotificationReceived

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "notifID", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/interfaces.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_invokeListeners", 
    "_setListenerClass", 
    "addListener", 
    "addMutualListeners", 
    "clear", 
    "getListenersIterator", 
    "hasListener", 
    "removeListener", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.wgcg.subscriptions.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.wgcg.subscriptions.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listenerClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mutualListeners"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/listeners_collection.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.WebListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addListener", 
    "getListenersIterator", 
    "notify"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.wgcg.subscriptions.WebListeners.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.WebListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.WebListeners.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.WebListeners", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgcg.subscriptions.WebListeners.notify

- Kind: method
- Signature: (self, eventType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.WebListeners", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventType"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/subscriptions.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onAccountAppsReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onAccountClanInfoReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onAccountClanProfileChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onAccountInvitesReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanAppStateChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanAppsCountReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanEnableChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanInfoReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanInvitesCountReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanInvitesStateChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onMembersListChanged (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — DECLARES_METHOD → gui.wgcg.subscriptions.IClanListener.onWgncNotificationReceived (Runtime class dictionary)
- gui.wgcg.subscriptions.IClanListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.addListener (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.clear (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.hasListener (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.removeListener (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.resume (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — DECLARES_METHOD → gui.wgcg.subscriptions.ListenersCollection.suspend (Runtime class dictionary)
- gui.wgcg.subscriptions.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.wgcg.subscriptions.WebListeners — DECLARES_METHOD → gui.wgcg.subscriptions.WebListeners.addListener (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners — DECLARES_METHOD → gui.wgcg.subscriptions.WebListeners.getListenersIterator (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners — DECLARES_METHOD → gui.wgcg.subscriptions.WebListeners.notify (Runtime class dictionary)
- gui.wgcg.subscriptions.WebListeners — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:25Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
