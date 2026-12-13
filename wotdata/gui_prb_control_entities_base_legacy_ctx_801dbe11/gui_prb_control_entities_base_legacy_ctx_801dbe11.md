# gui.prb_control.entities.base.legacy.ctx runtime API

- Module: gui.prb_control.entities.base.legacy.ctx
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:44Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.legacy.ctx

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AssignLegacyCtx", 
    "CTRL_ENTITY_TYPE", 
    "ChangeCommentCtx", 
    "ChangeDivisionCtx", 
    "ChangeOpenedCtx", 
    "GetLegacyRosterCtx", 
    "GroupAssignLegacyCtx", 
    "GroupSwapBetweenTeamLegacyCtx", 
    "GroupSwapInTeamLegacyCtx", 
    "JoinLegacyCtx", 
    "JoinLegacyModeCtx", 
    "KickPlayerCtx", 
    "LeaveLegacyCtx", 
    "LegacyRequestCtx", 
    "PREBATTLE_COMMENT_MAX_LENGTH", 
    "PrbCtrlRequestCtx", 
    "ReprInjector", 
    "SetPlayerStateCtx", 
    "SetTeamStateCtx", 
    "SwapTeamsCtx", 
    "TeamSettingsCtx", 
    "_CTRL_ENTITY_TYPE", 
    "_FUNCTIONAL_FLAG", 
    "_REQUEST_TYPE", 
    "g_currentVehicle", 
    "prb_getters", 
    "prb_settings", 
    "truncate_utf8"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AssignLegacyCtx__errorString", 
    "_AssignLegacyCtx__pID", 
    "_AssignLegacyCtx__roster", 
    "getLastErrorString", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster", 
    "onResponseReceived", 
    "setErrorString"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeCommentCtx__comment", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.isCommentChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeDivisionCtx__division", 
    "getDivision", 
    "getRequestType", 
    "isDivisionChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.isDivisionChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChangeOpenedCtx__isOpened", 
    "getRequestType", 
    "isOpened", 
    "isOpenedChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpenedChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_GetLegacyRosterCtx__prbID", 
    "getPrbID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getPrbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_GroupAssignLegacyCtx__group", 
    "_GroupAssignLegacyCtx__pID", 
    "_GroupAssignLegacyCtx__roster", 
    "getGroup", 
    "getPlayerID", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_GroupSwapBetweenTeamLegacyCtx__lane", 
    "getGroup", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_GroupSwapInTeamLegacyCtx__fromLane", 
    "_GroupSwapInTeamLegacyCtx__roster", 
    "_GroupSwapInTeamLegacyCtx__toLane", 
    "getGroups", 
    "getRequestType", 
    "getRoster"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRoster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_JoinLegacyCtx__prbClusterId", 
    "_JoinLegacyCtx__prbID", 
    "getBonusType", 
    "getID", 
    "getPrbClusterId", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getPrbClusterId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getBonusType", 
    "getID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx"
}

### gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx"
}

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerCtx__pID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx"
}

### gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx"
}

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx"
}

### gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getPrbTypeName"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx.getPrbTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PREBATTLE_COMMENT_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_PrbCtrlRequestCtx__ctrlType", 
    "_PrbCtrlRequestCtx__entityID", 
    "_PrbCtrlRequestCtx__entityType", 
    "_PrbCtrlRequestCtx__flags", 
    "_PrbCtrlRequestCtx__isForced", 
    "addFlags", 
    "clearFlags", 
    "getCtrlType", 
    "getCtrlTypeName", 
    "getEnityID", 
    "getEntityType", 
    "getFlags", 
    "getFlagsToStrings", 
    "hasFlags", 
    "isForced", 
    "removeFlags", 
    "setForced"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx"
}

### gui.prb_control.entities.base.legacy.ctx.ReprInjector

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

### gui.prb_control.entities.base.legacy.ctx.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ReprInjector"
}

### gui.prb_control.entities.base.legacy.ctx.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.ReprInjector"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_SetPlayerStateCtx__errorString", 
    "_SetPlayerStateCtx__isInitial", 
    "_SetPlayerStateCtx__isReadyState", 
    "doVehicleValidation", 
    "getLastErrorString", 
    "getRequestType", 
    "getVehicleInventoryID", 
    "isInitial", 
    "isReadyState", 
    "onResponseReceived", 
    "setErrorString", 
    "silently"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.doVehicleValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getLastErrorString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.onResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.setErrorString

- Kind: method
- Signature: (self, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SetTeamStateCtx__gamePlayMask", 
    "_SetTeamStateCtx__isReadyState", 
    "_SetTeamStateCtx__team", 
    "getGamePlayMask", 
    "getRequestType", 
    "getTeam", 
    "isReadyState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.isReadyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx"
}

### gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TeamSettingsCtx__comment", 
    "_TeamSettingsCtx__isOpened", 
    "_isRequestToCreate", 
    "areSettingsChanged", 
    "getComment", 
    "getRequestType", 
    "isCommentChanged", 
    "isOpened", 
    "isOpenedChanged", 
    "setComment", 
    "setOpened"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.areSettingsChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isCommentChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpened

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpenedChanged

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setComment

- Kind: method
- Signature: (self, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setOpened

- Kind: method
- Signature: (self, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx"
}

### gui.prb_control.entities.base.legacy.ctx._CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.ctx._FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.prb_control.entities.base.legacy.ctx._REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.ctx.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.prb_control.entities.base.legacy.ctx.truncate_utf8

- Kind: function
- Signature: (utf8str, maxbytes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.AssignLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeCommentCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx.isDivisionChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeDivisionCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ChangeOpenedCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getPrbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GetLegacyRosterCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getGroup (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupAssignLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getGroup (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapBetweenTeamLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getGroups (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx.getRoster (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.GroupSwapInTeamLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getPrbClusterId (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.JoinLegacyModeCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.KickPlayerCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.LeaveLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx.getPrbTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ReprInjector.simple (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.ReprInjector.withParent (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.doVehicleValidation (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getLastErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.getVehicleInventoryID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isInitial (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.onResponseReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx.setErrorString (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetPlayerStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.getTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx.isReadyState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SetTeamStateCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.SwapTeamsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.areSettingsChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isCommentChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.isOpenedChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx.setOpened (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.ctx.TeamSettingsCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx._CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx._FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx._REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.ctx — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.ctx — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.ctx — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:44Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 98 relationships.
