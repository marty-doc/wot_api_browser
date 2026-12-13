# gui.prb_control.entities.stronghold.unit.permissions runtime API

- Module: gui.prb_control.entities.stronghold.unit.permissions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:58Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.stronghold.unit.permissions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CLAN_MEMBER_FLAGS", 
    "IUnitPermissions", 
    "ReprInjector", 
    "StrongholdBrowserPermissions", 
    "StrongholdPermissions", 
    "UNIT_FLAGS", 
    "UNIT_ROLE", 
    "UNIT_ROLE_BY_RESERVE_TYPE", 
    "UnitPermissions"
  ]
}

### gui.prb_control.entities.stronghold.unit.permissions.CLAN_MEMBER_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions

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

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector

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

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.ReprInjector"
}

### gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.ReprInjector"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions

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

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canAssignToSlot", 
    "canChangeConsumables", 
    "canChangeExtraEquipmentRole", 
    "canChangeLeadership", 
    "canChangeUnitState", 
    "canCreateSquad", 
    "canKick", 
    "canReassignToSlot", 
    "canSendInvite", 
    "canSetVehicle", 
    "canStealLeadership", 
    "isClanLead", 
    "isClanStaffOfficer", 
    "isClanSubLead", 
    "isEquipmentCommander", 
    "isInIdle", 
    "isNotFreezed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.permissions.UnitPermissions"
  ]
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeExtraEquipmentRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanStaffOfficer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanSubLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isEquipmentCommander

- Kind: method
- Signature: (self, equipmentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isInIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isNotFreezed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UNIT_FLAGS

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

### gui.prb_control.entities.stronghold.unit.permissions.UNIT_ROLE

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

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions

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

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canAssignToSlot

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeClosedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeRosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeUnitState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canKick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canLead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canReassignToSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStealLeadership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

### gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.isCommander

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.stronghold.unit.permissions.CLAN_MEMBER_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.IUnitPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdBrowserPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeExtraEquipmentRole (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanStaffOfficer (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isClanSubLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isEquipmentCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isInIdle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions.isNotFreezed (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.StrongholdPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.UnitPermissions (Runtime class __bases__)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canAssignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeClosedSlots (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeConsumables (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeRosters (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeUnitState (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canLead (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canReassignToSlot (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetReady (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canSetVehicle (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStartBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStealLeadership (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopAutoSearch (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.canStopBattleQueue (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — DECLARES_METHOD → gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions.isCommander (Runtime class dictionary)
- gui.prb_control.entities.stronghold.unit.permissions.UnitPermissions — INHERITS → gui.prb_control.entities.base.unit.permissions.IUnitPermissions (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:58Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 66 relationships.
