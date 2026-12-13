# gui.prb_control.entities.base.unit.permissions runtime API

- Module: gui.prb_control.entities.base.unit.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:49Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IPrbPermissions", 
    "IUnitPermissions", 
    "ReprInjector", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UnitFlags", 
    "UnitIntroPermissions", 
    "UnitPermissions", 
    "account_helpers"
  ]
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad", 
    "canExitFromQueue", 
    "canSendInvite", 
    "hasSquadArrow"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canExitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IPrbPermissions.hasSquadArrow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IPrbPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.IUnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.permissions.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.ReprInjector"
}

### gui.prb_control.entities.base.unit.permissions.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.ReprInjector"
}

### gui.prb_control.entities.base.unit.permissions.UNIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_FINISHED", 
    "CHANGED_STATE_ASQ", 
    "DEFAULT", 
    "DEV_MODE", 
    "EXTERNAL_LEGIONARIES_MATCHING", 
    "FINISH_ASSEMBLING", 
    "INVITE_ONLY", 
    "IN_ARENA", 
    "IN_PRE_ARENA", 
    "IN_QUEUE", 
    "IN_ROSTER_WAIT", 
    "IN_SEARCH", 
    "IS_DYNAMIC", 
    "IS_EXTERNAL_LOCK", 
    "KEEP_OFFLINE_ROSTER", 
    "LOCKED", 
    "MODAL_STATES", 
    "PRE_QUEUE", 
    "PRE_SEARCH", 
    "RATED_BATTLE_FORBIDDEN", 
    "SORTIES_FORBIDDEN"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.permissions.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_UnitFlags__flags", 
    "_UnitFlags__flagsDiff", 
    "_UnitFlags__isReady", 
    "isArenaFinished", 
    "isArenaFinishedChanged", 
    "isChanged", 
    "isDevMode", 
    "isExternalLegionariesMatchingChanged", 
    "isExternalLocked", 
    "isExternalLockedStateChanged", 
    "isFinishAssembling", 
    "isFinishAssemblingStateChanged", 
    "isFreezed", 
    "isInArena", 
    "isInArenaChanged", 
    "isInExternalLegionariesMatching", 
    "isInIdle", 
    "isInQueue", 
    "isInQueueChanged", 
    "isInSearch", 
    "isLocked", 
    "isLockedStateChanged", 
    "isOnlyRosterWaitChanged", 
    "isOpened", 
    "isOpenedStateChanged", 
    "isReady", 
    "isSearchStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinishedChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isDevMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLegionariesMatchingChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssemblingStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArenaChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInExternalLegionariesMatching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueueChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isLockedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOnlyRosterWaitChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpenedStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitFlags.isSearchStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitFlags"
}

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "canChangeVehicle", 
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeClosedSlots", 
    "canChangeComment", 
    "canChangeConsumables", 
    "canChangeLeadership", 
    "canChangeRosters", 
    "canChangeUnitState", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canLead", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetReady", 
    "canSetVehicle", 
    "canStartAutoSearch", 
    "canStartBattleQueue", 
    "canStealLeadership", 
    "canStopAutoSearch", 
    "canStopBattleQueue", 
    "isCommander"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.IUnitPermissions"
  ]
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.base.unit.permissions.UnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canExitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IPrbPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IPrbPermissions.hasSquadArrow (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IPrbPermissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.IUnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.IUnitPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinished (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isArenaFinishedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isDevMode (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLegionariesMatchingChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLocked (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isExternalLockedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssembling (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isFinishAssemblingStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isFreezed (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArena (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInArenaChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInExternalLegionariesMatching (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInIdle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInQueueChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isInSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isLocked (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isLockedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isOnlyRosterWaitChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isOpenedStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitFlags.isSearchStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitIntroPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.base.unit.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.unit.permissions.UnitPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.unit.permissions — IMPORTS → account_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:49Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 79 relationships.
