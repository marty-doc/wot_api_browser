# gui.clans.interfaces runtime API

- Module: gui.clans.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:48Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.clans.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IClanListener"
  ]
}

### gui.clans.interfaces.IClanListener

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

### gui.clans.interfaces.IClanListener.onAccountAppsReceived

- Kind: method
- Signature: (self, applications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onAccountClanInfoReceived

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onAccountClanProfileChanged

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onAccountInvitesReceived

- Kind: method
- Signature: (self, invites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onAccountWebVitalInfoChanged

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanAppStateChanged

- Kind: method
- Signature: (self, appId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanAppsCountReceived

- Kind: method
- Signature: (self, clanDbID, appsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanEnableChanged

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanInfoReceived

- Kind: method
- Signature: (self, clanDbID, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanInvitesCountReceived

- Kind: method
- Signature: (self, clanDbID, invitesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanInvitesStateChanged

- Kind: method
- Signature: (self, inviteIds, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onClanWebVitalInfoChanged

- Kind: method
- Signature: (self, clanDbID, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onMembersListChanged

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

### gui.clans.interfaces.IClanListener.onWgncNotificationReceived

- Kind: method
- Signature: (self, notifID, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.clans.interfaces.IClanListener"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onAccountAppsReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onAccountClanInfoReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onAccountClanProfileChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onAccountInvitesReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanAppStateChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanAppsCountReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanEnableChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanInfoReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanInvitesCountReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanInvitesStateChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onMembersListChanged (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — DECLARES_METHOD → gui.clans.interfaces.IClanListener.onWgncNotificationReceived (Runtime class dictionary)
- gui.clans.interfaces.IClanListener — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:48Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
