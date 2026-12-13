# gui.wgcg.subscriptions runtime API

- Module: gui.wgcg.subscriptions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:06Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.wgcg.subscriptions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 18, 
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
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onAccountClanInfoReceived

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onAccountInvitesReceived

- Kind: method
- Signature: (self, invites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanAppStateChanged

- Kind: method
- Signature: (self, appId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanAppsCountReceived

- Kind: method
- Signature: (self, clanDbID, appsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanInfoReceived

- Kind: method
- Signature: (self, clanDbID, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanInvitesCountReceived

- Kind: method
- Signature: (self, clanDbID, invitesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanInvitesStateChanged

- Kind: method
- Signature: (self, inviteIds, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onMembersListChanged

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.IClanListener.onWgncNotificationReceived

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.IClanListener"
}

### gui.wgcg.subscriptions.ListenersCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.ListenersCollection"
}

### gui.wgcg.subscriptions.WebListeners

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
}

### gui.wgcg.subscriptions.WebListeners.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
}

### gui.wgcg.subscriptions.WebListeners.notify

- Kind: method
- Signature: (self, eventType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgcg.subscriptions.WebListeners"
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

- 2026-12-13T12:31:06Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 30 relationships.
