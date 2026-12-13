# gui.prb_control.factories.LegacyFactory runtime API

- Module: gui.prb_control.factories.LegacyFactory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:02Z
- Symbols: 129
- Resources: 0

## Runtime symbols

### gui.prb_control.factories.LegacyFactory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "BattleSessionEntity", 
    "BattleSessionEntryPoint", 
    "BattleSessionListEntryPoint", 
    "CTRL_ENTITY_TYPE", 
    "ControlFactory", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "LeaveLegacyCtx", 
    "LegacyFactory", 
    "LegacyInitEntity", 
    "LegacyIntroEntity", 
    "LegacyIntroEntryPoint", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PlayerDecorator", 
    "TrainingEntity", 
    "TrainingEntryPoint", 
    "TrainingIntroEntity", 
    "TrainingIntroEntryPoint", 
    "_SUPPORTED_INTRO_BY_TYPE", 
    "collectLegacyEntity", 
    "collectLegacyEntryPoint", 
    "collectLegacyEntryPointByType", 
    "extendSupportedIntroByType", 
    "prb_getters", 
    "registerLegacyEntity", 
    "registerLegacyEntryPoint", 
    "registerLegacyEntryPointByType"
  ]
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_goToHangar", 
    "_setPlayerReady", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getQueueType", 
    "getRoles", 
    "getRosters", 
    "getTeamLimits", 
    "init", 
    "isGUIProcessed", 
    "prb_onPlayerRosterChanged", 
    "prb_onPlayerStateChanged", 
    "prb_onRosterReceived", 
    "prb_onSettingUpdated", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity._setPlayerReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRoles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getTeamLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.isGUIProcessed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerRosterChanged

- Kind: method
- Signature: (self, pID, prevRoster, roster, actorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onRosterReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onSettingUpdated

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntity"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "create", 
    "join", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "create", 
    "isVisualOnly", 
    "join", 
    "makeDefCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.isVisualOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.CTRL_ENTITY_TYPE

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

### gui.prb_control.factories.LegacyFactory.ControlFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_createEntityByType", 
    "_createEntryByAction", 
    "_createEntryByType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntityByType

- Kind: method
- Signature: (cls, entityType, available, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByAction

- Kind: method
- Signature: (cls, action, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByType

- Kind: method
- Signature: (cls, entryType, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.ControlFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.ControlFactory"
}

### gui.prb_control.factories.LegacyFactory.FUNCTIONAL_FLAG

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

### gui.prb_control.factories.LegacyFactory.FunctionalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_FunctionalState__getQueueTypeByPrbType", 
    "ctrlTypeID", 
    "doLeaveToAcceptInvite", 
    "entityTypeID", 
    "funcFlags", 
    "funcState", 
    "hasLockedState", 
    "hasModalEntity", 
    "isInLegacy", 
    "isInPreQueue", 
    "isInSpecialPrebattle", 
    "isInUnit", 
    "isIntroMode", 
    "isNavigationDisabled", 
    "isQueueSelected", 
    "isReadyActionSupported", 
    "rosterType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.LegacyFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.doLeaveToAcceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInSpecialPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isInUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isNavigationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.FunctionalState.isReadyActionSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.FunctionalState"
}

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx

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

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx"
}

### gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LegacyFactory__createByAccountState", 
    "_LegacyFactory__createByFlags", 
    "_LegacyFactory__createByPrbType", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createPlayerInfo", 
    "createStateEntity"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByAccountState

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByFlags

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByPrbType

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createPlayerInfo

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyFactory.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyFactory"
}

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity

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

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity._LegacyInitEntity__isPrebattleInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onRosterReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onSettingsReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyInitEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity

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

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity._onListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint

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

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.makeDefCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.select

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.LegacyFactory.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.prb_control.factories.LegacyFactory.PlayerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_TrainingEntity__enterTrainingRoom", 
    "_TrainingEntity__onPlayerReady", 
    "_TrainingEntity__onSettingChanged", 
    "_TrainingEntity__updateTrainingLimits", 
    "_TrainingEntity__updateVehiclesWatcher", 
    "_TrainingEntity__validateStatus", 
    "_createActionsValidator", 
    "_setPlayerReady", 
    "_validateStatusIfModeChanged", 
    "assign", 
    "canPlayerDoAction", 
    "changeArenaGui", 
    "changeArenaVoip", 
    "changeSettings", 
    "changeUserObserverStatus", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getRosters", 
    "getTeamLimits", 
    "hasGUIPage", 
    "init", 
    "prb_onPlayerStateChanged", 
    "prb_onPropertyUpdated", 
    "resetPlayerState", 
    "showGUI"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntity"
  ]
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__enterTrainingRoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onPlayerReady

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateTrainingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__validateStatus

- Kind: method
- Signature: (self, resetResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._setPlayerReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity._validateStatusIfModeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.assign

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.canPlayerDoAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaGui

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaVoip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.changeUserObserverStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.getRosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.getTeamLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.hasGUIPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPlayerStateChanged

- Kind: method
- Signature: (self, pID, roster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPropertyUpdated

- Kind: method
- Signature: (self, propertyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.resetPlayerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntity.showGUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "canCreate", 
    "create"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint"
  ]
}

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.canCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingEntryPoint"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar", 
    "doAction", 
    "doSelectAction", 
    "fini", 
    "getPermissions", 
    "init"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity"
  ]
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.getPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.LegacyFactory.TrainingIntroEntity"
}

### gui.prb_control.factories.LegacyFactory.TrainingIntroEntryPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint"
  ]
}

### gui.prb_control.factories.LegacyFactory.collectLegacyEntity

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.collectLegacyEntryPoint

- Kind: function
- Signature: (queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.collectLegacyEntryPointByType

- Kind: function
- Signature: (pbrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.extendSupportedIntroByType

- Kind: function
- Signature: (items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.registerLegacyEntity

- Kind: function
- Signature: (pbrType, entityCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.registerLegacyEntryPoint

- Kind: function
- Signature: (actionName, entryPointCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.prb_control.factories.LegacyFactory.registerLegacyEntryPointByType

- Kind: function
- Signature: (pbrType, entryPointCls)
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

- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getQueueType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRoles (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getRosters (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.isGUIProcessed (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.prb_onSettingUpdated (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.isVisualOnly (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.BattleSessionListEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory._createEntityByType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory._createEntryByType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.ControlFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.ControlFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.FunctionalState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getID (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LeaveLegacyCtx — INHERITS → gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByAccountState (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByFlags (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory._LegacyFactory__createByPrbType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntry (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createPlayerInfo (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyFactory.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyFactory — INHERITS → gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyInitEntity._LegacyInitEntity__isPrebattleInited (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyInitEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyInitEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onRosterReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyInitEntity.prb_onSettingsReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyInitEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.BaseLegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity._onListReceived (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getConfirmDialogMeta (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getEntityType (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntity.leave (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntity — INHERITS → gui.prb_control.entities.base.legacy.entity._LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.join (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.makeDefCtx (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint.select (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.LegacyIntroEntryPoint — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.PlayerDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__enterTrainingRoom (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__onSettingChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateTrainingLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__updateVehiclesWatcher (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._TrainingEntity__validateStatus (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._setPlayerReady (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity._validateStatusIfModeChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.assign (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.canPlayerDoAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaGui (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.changeArenaVoip (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.changeSettings (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.changeUserObserverStatus (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.getRosters (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.getTeamLimits (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.hasGUIPage (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.prb_onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.resetPlayerState (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntity.showGUI (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.canCreate (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingEntryPoint.create (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.fini (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.getPermissions (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — DECLARES_METHOD → gui.prb_control.factories.LegacyFactory.TrainingIntroEntity.init (Runtime class dictionary)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntity — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntity (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory.TrainingIntroEntryPoint — INHERITS → gui.prb_control.entities.base.legacy.entity.LegacyIntroEntryPoint (Runtime class __bases__)
- gui.prb_control.factories.LegacyFactory — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:02Z | runtime_introspection | Read-only REPL inventory: 129 symbols and 121 relationships.
