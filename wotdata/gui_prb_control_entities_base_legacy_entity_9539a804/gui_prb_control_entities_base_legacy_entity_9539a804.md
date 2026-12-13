# gui.prb_control.entities.base.legacy.entity runtime API

- Module: gui.prb_control.entities.base.legacy.entity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:44Z
- Symbols: 226
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.legacy.entity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BaseLegacyEntity", 
    "BasePrbEntity", 
    "BasePrbEntryPoint", 
    "BigWorld", 
    "CTRL_ENTITY_TYPE", 
    "FUNCTIONAL_FLAG", 
    "ILegacyIntroListener", 
    "ILegacyListener", 
    "ILegacyPermissions", 
    "JoinLegacyModeCtx", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LegacyActionsValidator", 
    "LegacyEntity", 
    "LegacyEntryPoint", 
    "LegacyInitEntity", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "LegacyIntroPermissions", 
    "LegacyLimits", 
    "LegacyPermissions", 
    "ListenersCollection", 
    "PREBATTLE_ACCOUNT_STATE", 
    "PREBATTLE_ERRORS", 
    "PREBATTLE_INIT_STEP", 
    "PREBATTLE_RESTRICTION", 
    "PREBATTLE_ROSTER", 
    "PrbCooldownManager", 
    "REQUEST_COOLDOWN", 
    "REQUEST_TYPE", 
    "SoftException", 
    "SystemMessages", 
    "_LegacyEntity", 
    "account_helpers", 
    "decodeRoster", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "makePrebattleSettings", 
    "messages", 
    "prb_getters", 
    "prb_items", 
    "rally_dialog_meta", 
    "typing"
  ]
}

### gui.prb_control.entities.base.legacy.entity.ARENA_BONUS_TYPE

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

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_getRoleByDatabaseID", 
    "_goToHangar", 
    "exitFromQueue", 
    "fini", 
    "getCtrlType", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getPlayersStateStats", 
    "getRoles", 
    "getRosterKey", 
    "getRosters", 
    "getSettings", 
    "getTeamState", 
    "hasGUIPage", 
    "init", 
    "isGUIProcessed"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity"
  ]
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._getRoleByDatabaseID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.exitFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfoByDbID

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayersStateStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRoles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosterKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.isGUIProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_BasePrbEntity__showDefaultDialog", 
    "_createActionsValidator", 
    "_createCooldownManager", 
    "_createScheduler", 
    "_goToHangar", 
    "canDoActionWithoutVehicle", 
    "canInvite", 
    "canKeepMode", 
    "canPlayerDoAction", 
    "canSwitch", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getConfirmDialogMeta", 
    "getCtrlType", 
    "getEntityType", 
    "getID", 
    "getIntroType", 
    "getPermissions", 
    "getQueueType", 
    "getRequestCtx", 
    "hasLockedState", 
    "init", 
    "invalidate", 
    "isActive", 
    "isCommander", 
    "isInCoolDown", 
    "isInQueue", 
    "isPlayerJoined", 
    "leave", 
    "rejoin", 
    "request", 
    "resetCoolDown", 
    "resetPlayerState", 
    "restore", 
    "setCoolDown", 
    "showDialog", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.IActionsValidator", 
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createCooldownManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canDoActionWithoutVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canInvite

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canSwitch

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.fini

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getIntroType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getRequestCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.init

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.setCoolDown

- Kind: method
- Signature: (self, requestType, coolDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntity"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "canCreate", 
    "canJoin", 
    "configure", 
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx", 
    "select", 
    "setAccountsToInvite", 
    "setExtData", 
    "setKeepCurrentView"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.PrbFunctionalFlags"
  ]
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canJoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.configure

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.isVisualOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setAccountsToInvite

- Kind: method
- Signature: (self, accountsToInvite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setExtData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setKeepCurrentView

- Kind: method
- Signature: (self, keepCurrentView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.CTRL_ENTITY_TYPE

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

### gui.prb_control.entities.base.legacy.entity.FUNCTIONAL_FLAG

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

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onLegacyListReceived", 
    "onLegacyRosterReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyRosterReceived

- Kind: method
- Signature: (self, prebattleID, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyListener"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeDivision", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeSetting", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSetTeamState", 
    "canStartBattle", 
    "isCreator"
  ], 
  "bases": [
    "gui.prb_control.entities.base.permissions.IPrbPermissions"
  ]
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canStartBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.isCreator

- Kind: method
- Signature: (cls, roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ILegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx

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

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx"
}

### gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx"
}

### gui.prb_control.entities.base.legacy.entity.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.legacy.entity.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.legacy.entity.LegacyActionsValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_createActionsValidator", 
    "_getPlayersStateStats", 
    "_getRoleByDatabaseID", 
    "_processValidationResult", 
    "_setPlayerNotReady", 
    "_setPlayerReady", 
    "_setTeamNotReady", 
    "_setTeamReady", 
    "assign", 
    "fini", 
    "getBonusType", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getID", 
    "getLimits", 
    "getPermissions", 
    "getPlayerInfo", 
    "getPlayerInfoByDbID", 
    "getPlayerTeam", 
    "getProps", 
    "getRoles", 
    "getRosterKey", 
    "getSettings", 
    "getTeamState", 
    "hasLockedState", 
    "init", 
    "isCommander", 
    "isPlayerJoined", 
    "kickPlayer", 
    "leave", 
    "prb_onKickedFromQueue", 
    "prb_onPlayerAdded", 
    "prb_onPlayerRemoved", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "prb_onTeamStatesReceived", 
    "resetPlayerState", 
    "sendInvites", 
    "setLimits", 
    "setPlayerState", 
    "setTeamState", 
    "swapTeams"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._getPlayersStateStats

- Kind: method
- Signature: (self, rosterKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._getRoleByDatabaseID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._processValidationResult

- Kind: method
- Signature: (self, ctx, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamNotReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfoByDbID

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRoles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRosterKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.getTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.isCommander

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.isPlayerJoined

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.kickPlayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onKickedFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerAdded

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRemoved

- Kind: method
- Signature: (self, pID, roster, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged

- Kind: method
- Signature: (self, pID, prevRoster, roster, actorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onRosterReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onSettingUpdated

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onTeamStatesReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.sendInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setLimits

- Kind: method
- Signature: (self, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setPlayerState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.setTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntity.swapTeams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LegacyInitEntity__isPrebattleInited", 
    "fini", 
    "init", 
    "prb_onRosterReceived", 
    "prb_onSettingsReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity._LegacyInitEntity__isPrebattleInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onRosterReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onSettingsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyInitEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onListReceived", 
    "fini", 
    "getConfirmDialogMeta", 
    "getEntityType", 
    "getPermissions", 
    "init", 
    "leave"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity._onListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "join", 
    "makeDefCtx", 
    "select"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntryPoint"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "canCreateSquad"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.limits.LimitsCollection"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "canAssignToTeam", 
    "canChangeArena", 
    "canChangeArenaVOIP", 
    "canChangeComment", 
    "canChangeGamePlayMask", 
    "canChangePlayerTeam", 
    "canChangeVehicle", 
    "canCreateSquad", 
    "canKick", 
    "canMakeOpenedClosed", 
    "canSendInvite", 
    "canSetTeamState"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions"
  ]
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canAssignToTeam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArenaVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeComment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeGamePlayMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangePlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canCreateSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canKick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canMakeOpenedClosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSendInvite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSetTeamState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.LegacyPermissions"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection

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

### gui.prb_control.entities.base.legacy.entity.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.ListenersCollection"
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ACCOUNT_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AFK", 
    "IN_BATTLE", 
    "MAIN_STATE_MASK", 
    "NOT_READY", 
    "OFFLINE", 
    "READY", 
    "UNKNOWN"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ERRORS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INSUFFICIENT_ROLE", 
    "INVALID_VEHICLE", 
    "OBSERVERS_LIMIT", 
    "ONSLAUGHT_ROSTER_LIMIT", 
    "PLAYERS_LIMIT", 
    "PROHIBITED_ARENA_TYPE", 
    "ROSTER_LIMIT"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_INIT_STEP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INITED", 
    "ROSTERS_RECEIVED", 
    "SETTING_RECEIVED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "CREW_NOT_FULL", 
    "HAS_PLAYER_IN_BATTLE", 
    "LIMIT_AMMO", 
    "LIMIT_AT_SPG", 
    "LIMIT_CLASSES", 
    "LIMIT_CLASS_LEVEL", 
    "LIMIT_COMPONENTS", 
    "LIMIT_HEAVY_TANK", 
    "LIMIT_LEVEL", 
    "LIMIT_LIGHT_TANK", 
    "LIMIT_MAX_COUNT", 
    "LIMIT_MAX_OBSERVERS", 
    "LIMIT_MEDIUM_TANK", 
    "LIMIT_MIN_COUNT", 
    "LIMIT_NATIONS", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_SHELLS", 
    "LIMIT_SPG", 
    "LIMIT_TAGS", 
    "LIMIT_TOTAL_LEVEL", 
    "LIMIT_VEHICLES", 
    "PREVIEW_VEHICLE_IS_PRESENT", 
    "SERVER_LIMITS", 
    "TEAM_IS_IN_QUEUE", 
    "TUTORIAL_NOT_FINISHED", 
    "UNDEFINED", 
    "UNIT_NOT_FULL", 
    "UNSUITABLE_VEHICLE_FOR_BATTLE_ROYALE", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CLASS_LIMITS", 
    "VEHICLE_EPIC_ONLY", 
    "VEHICLE_GROUP_IS_NOT_READY", 
    "VEHICLE_GROUP_MIN", 
    "VEHICLE_GROUP_REQUIRED", 
    "VEHICLE_IGR_RENTALS_IS_OVER", 
    "VEHICLE_INVALID_STATES", 
    "VEHICLE_IN_BATTLE", 
    "VEHICLE_IN_PREMIUM_IGR_ONLY", 
    "VEHICLE_NOT_PRESENT", 
    "VEHICLE_NOT_READY", 
    "VEHICLE_NOT_SUPPORTED", 
    "VEHICLE_RENTALS_IS_OVER", 
    "VEHICLE_ROAMING", 
    "VEHICLE_ROTATION_GROUP_LOCKED", 
    "VEHICLE_TELECOM_RENTALS_IS_OVER", 
    "VEHICLE_WILL_BE_UNLOCKED", 
    "VEHICLE_WOT_PLUS_EXCLUSIVE_UNAVAILABLE", 
    "getVehClassRestrictions", 
    "getVehClassTags", 
    "inVehClassLimit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION"
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER.getRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER"
}

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PrbCooldownManager"
}

### gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity.PrbCooldownManager"
}

### gui.prb_control.entities.base.legacy.entity.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.legacy.entity.REQUEST_TYPE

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

### gui.prb_control.entities.base.legacy.entity.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.prb_control.entities.base.legacy.entity._LegacyEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "request"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity", 
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.prb_control.entities.base.legacy.entity._LegacyEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity._LegacyEntity.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.entity._LegacyEntity"
}

### gui.prb_control.entities.base.legacy.entity.decodeRoster

- Kind: function
- Signature: (roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.entities.base.legacy.entity.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.prb_control.entities.base.legacy.entity.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.prb_control.entities.base.legacy.entity.makePrebattleSettings

- Kind: function
- Signature: (settings=)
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

- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.exitFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getRosters (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity.isGUIProcessed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity._BasePrbEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createCooldownManager (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity._createScheduler (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canDoActionWithoutVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.canSwitch (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getCtrlType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getIntroType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.getRequestCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.invalidate (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isActive (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isInQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.rejoin (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.restore (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.setCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showDialog (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntity.showGUI (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.actions_validator.IActionsValidator (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntity — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.canJoin (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.configure (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setAccountsToInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setExtData (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint.setKeepCurrentView (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.BasePrbEntryPoint — INHERITS → gui.prb_control.entities.base.entity.PrbFunctionalFlags (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener.onLegacyRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyIntroListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeDivision (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canChangeSetting (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.canStartBattle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ILegacyPermissions.isCreator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ILegacyPermissions — INHERITS → gui.prb_control.entities.base.permissions.IPrbPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.JoinLegacyModeCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyActionsValidator — INHERITS → gui.prb_control.entities.base.actions_validator.ActionsValidatorComposite (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._getPlayersStateStats (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._getRoleByDatabaseID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._processValidationResult (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamNotReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity._setTeamReady (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.assign (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getBonusType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerInfoByDbID (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getPlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getProps (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRoles (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getRosterKey (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getSettings (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.getTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.isCommander (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.isPlayerJoined (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.kickPlayer (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onKickedFromQueue (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.prb_onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.sendInvites (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.setLimits (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.setPlayerState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.setTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntity.swapTeams (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntity — INHERITS → gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyInitEntity._LegacyInitEntity__isPrebattleInited (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyInitEntity.prb_onSettingsReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyInitEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.init (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity — INHERITS → gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyIntroPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyLimits — INHERITS → gui.prb_control.entities.base.limits.LimitsCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canAssignToTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArena (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeArenaVOIP (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeComment (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeGamePlayMask (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangePlayerTeam (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canChangeVehicle (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canCreateSquad (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canKick (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canMakeOpenedClosed (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSendInvite (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.LegacyPermissions.canSetTeamState (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.LegacyPermissions — INHERITS → gui.prb_control.entities.base.legacy.permissions.ILegacyPermissions (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_INIT_STEP — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PREBATTLE_ROSTER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity.PrbCooldownManager.lookupName (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity.PrbCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity._LegacyEntity.fini (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity — DECLARES_METHOD → gui.prb_control.entities.base.legacy.entity._LegacyEntity.request (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity._LegacyEntity — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.entity — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.entity — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → account_helpers (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → gui.prb_control.items.prb_items (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.entities.base.legacy.entity — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:44Z | runtime_introspection | Read-only REPL inventory: 226 symbols and 227 relationships.
