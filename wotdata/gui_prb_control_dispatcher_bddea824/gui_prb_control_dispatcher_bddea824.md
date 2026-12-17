# gui.prb_control.dispatcher runtime API

- Module: gui.prb_control.dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:42Z
- Symbols: 404
- Resources: 0

## Runtime symbols

### gui.prb_control.dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "AutoInvitesNotifier", 
    "ControlFactoryComposite", 
    "CreatePrbEntityCtx", 
    "ENTER_UNIT_MGR_RESET_ERRORS", 
    "ENTER_UNIT_MGR_RESTORE_ERRORS", 
    "EVENT_BUS_SCOPE", 
    "FUNCTIONAL_FLAG", 
    "FunctionalState", 
    "GUI_SETTINGS", 
    "IEventsCache", 
    "IGNORED_UNIT_BROWSER_ERRORS", 
    "IGNORED_UNIT_MGR_ERRORS", 
    "IGR_TYPE", 
    "IGameSessionController", 
    "IGlobalListener", 
    "IIGRController", 
    "ILobbyContext", 
    "IPrbControlLoader", 
    "IRentalsController", 
    "IWinbackController", 
    "InvitesManager", 
    "JoinUnitCtx", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ListenersCollection", 
    "NotSupportedEntity", 
    "PREBATTLE_RESTRICTION", 
    "PlayerDecorator", 
    "PrbCtrlRequestCtx", 
    "PrbStorageDecorator", 
    "QUEUE_TYPE", 
    "SquadEntity", 
    "SystemMessages", 
    "UNIT_NOTIFICATION_TO_DISPLAY", 
    "_CTRL_TYPE", 
    "_PrbControlLoader", 
    "_PrbPeripheriesHandler", 
    "_PreBattleDispatcher", 
    "_RQ_TYPE", 
    "_logger", 
    "actions", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "dispatcherFadeWrapper", 
    "events", 
    "finiDevFunctional", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "g_playerEvents", 
    "g_prbCtrlEvents", 
    "g_prbLoader", 
    "initDevFunctional", 
    "logging", 
    "messages", 
    "prb_getters", 
    "time", 
    "types", 
    "typing"
  ]
}

### gui.prb_control.dispatcher.AutoInvitesNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AutoInvitesNotifier__doNotify", 
    "_AutoInvitesNotifier__pe_onPrbAutoInvitesChanged", 
    "canAcceptInvite", 
    "fini", 
    "getInvite", 
    "getNotified", 
    "hasInvite", 
    "lobbyContext", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher.AutoInvitesNotifier._AutoInvitesNotifier__doNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.canAcceptInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.getInvite

- Kind: method
- Signature: (cls, prbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.getNotified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.hasInvite

- Kind: method
- Signature: (cls, prbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "prbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.AutoInvitesNotifier.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.AutoInvitesNotifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity", 
    "get"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

### gui.prb_control.dispatcher.ControlFactoryComposite.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "entityType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ControlFactoryComposite.get

- Kind: method
- Signature: (self, ctrlType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.CreatePrbEntityCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_CreatePrbEntityCtx__initCtx", 
    "clear", 
    "getInitCtx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx"
  ]
}

### gui.prb_control.dispatcher.CreatePrbEntityCtx.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.CreatePrbEntityCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.CreatePrbEntityCtx.getInitCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.CreatePrbEntityCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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

### gui.prb_control.dispatcher.FunctionalState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.prb_control.dispatcher.FunctionalState._FunctionalState__getQueueTypeByPrbType

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.doLeaveToAcceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isInLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isInPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isInSpecialPrebattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isInUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isNavigationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isQueueSelected

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.FunctionalState.isReadyActionSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.FunctionalState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/items/__init__.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.prb_control.dispatcher.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IEventsCache"
}

### gui.prb_control.dispatcher.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IEventsCache"
}

### gui.prb_control.dispatcher.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IEventsCache"
}

### gui.prb_control.dispatcher.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IEventsCache"
}

### gui.prb_control.dispatcher.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IEventsCache"
}

### gui.prb_control.dispatcher.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### gui.prb_control.dispatcher.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.dispatcher.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IGameSessionController"
}

### gui.prb_control.dispatcher.IGlobalListener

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

### gui.prb_control.dispatcher.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGlobalListener", 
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

### gui.prb_control.dispatcher.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGlobalListener", 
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

### gui.prb_control.dispatcher.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGlobalListener", 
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

### gui.prb_control.dispatcher.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IGlobalListener", 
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

### gui.prb_control.dispatcher.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.dispatcher.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IIGRController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.ILobbyContext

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

### gui.prb_control.dispatcher.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext"
}

### gui.prb_control.dispatcher.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext"
}

### gui.prb_control.dispatcher.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ILobbyContext", 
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

### gui.prb_control.dispatcher.IPrbControlLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "fini", 
    "getAutoInvitesNotifier", 
    "getDispatcher", 
    "getInvitesManager", 
    "getPeripheriesHandler", 
    "getStorage", 
    "init", 
    "isEnabled", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher.IPrbControlLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.getAutoInvitesNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.getDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.getInvitesManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.getPeripheriesHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.getStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IPrbControlLoader.setEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IPrbControlLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prb_control.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.dispatcher.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.dispatcher.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IWinbackController"
}

### gui.prb_control.dispatcher.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IWinbackController"
}

### gui.prb_control.dispatcher.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.IWinbackController"
}

### gui.prb_control.dispatcher.InvitesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_InvitesManager__acceptInvite", 
    "_InvitesManager__accept_onPostActionsStopped", 
    "_InvitesManager__clanInfo", 
    "_InvitesManager__clearAcceptChain", 
    "_InvitesManager__clearInvites", 
    "_InvitesManager__initReceivedInvites", 
    "_InvitesManager__isInviteSenderIgnored", 
    "_InvitesManager__onPrebattleInvitationsChanged", 
    "_InvitesManager__onPrebattleInvitesChanged", 
    "_InvitesManager__onPrebattleInvitesStatus", 
    "_InvitesManager__onSettingsChanged", 
    "_InvitesManager__onUserActionReceived", 
    "_InvitesManager__onUsersListReceived", 
    "_InvitesManager__refreshFriendInvitesAdd", 
    "_InvitesManager__refreshFriendInvitesRemove", 
    "_InvitesManager__refreshIgnoredInvitesAdd", 
    "_InvitesManager__refreshIgnoredInvitesRemove", 
    "_InvitesManager__updateNewPrebattleInvites", 
    "_InvitesManager__updateOldPrebattleInvites", 
    "_addInvite", 
    "_buildReceivedInvitesList", 
    "_delInvite", 
    "_getNewInviteMaker", 
    "_getOldInviteMaker", 
    "_makeInviteID", 
    "_rebuildInvitesLists", 
    "_updateInvite", 
    "acceptInvite", 
    "appLoader", 
    "canAcceptInvite", 
    "canDeclineInvite", 
    "canRevokeInvite", 
    "clear", 
    "declineInvite", 
    "fini", 
    "getInvite", 
    "getInvites", 
    "getReceivedInviteCount", 
    "getReceivedInvites", 
    "getSentInviteCount", 
    "getSentInvites", 
    "getUnreadCount", 
    "init", 
    "isAcceptChainActive", 
    "isInited", 
    "itemsCache", 
    "lobbyContext", 
    "onAvatarBecomePlayer", 
    "onUserNamesReceived", 
    "resetUnreadCount", 
    "revokeInvite", 
    "sessionProvider", 
    "settingsCore", 
    "start", 
    "usersStorage"
  ], 
  "bases": [
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__acceptInvite

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__accept_onPostActionsStopped

- Kind: method
- Signature: (self, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__clearAcceptChain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__clearInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__initReceivedInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__isInviteSenderIgnored

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "invite", 
      "user", 
      "friendsSetting"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitationsChanged

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitations"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitesChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitesStatus

- Kind: method
- Signature: (dbID, name, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dbID", 
      "name", 
      "status"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onUserActionReceived

- Kind: method
- Signature: (self, actionID, user, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "actionID", 
      "user"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshFriendInvitesAdd

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshFriendInvitesRemove

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshIgnoredInvitesAdd

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshIgnoredInvitesRemove

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__updateNewPrebattleInvites

- Kind: method
- Signature: (self, prbInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbInvites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._InvitesManager__updateOldPrebattleInvites

- Kind: method
- Signature: (self, prbInvites)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbInvites"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._addInvite

- Kind: method
- Signature: (self, invite, creator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "invite", 
      "creator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._buildReceivedInvitesList

- Kind: method
- Signature: (self, invitesLists)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitesLists"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._delInvite

- Kind: method
- Signature: (self, inviteID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inviteID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._getNewInviteMaker

- Kind: method
- Signature: (self, rosterGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosterGetter"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._getOldInviteMaker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 929, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._makeInviteID

- Kind: method
- Signature: (self, prebattleID, peripheryID, senderID, receiverID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID", 
      "senderID", 
      "receiverID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._rebuildInvitesLists

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager._updateInvite

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.acceptInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteID", 
      "postActions"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.canAcceptInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.canDeclineInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.canRevokeInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.declineInvite

- Kind: method
- Signature: (self, inviteID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inviteID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getInvite

- Kind: method
- Signature: (self, inviteID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inviteID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "incoming", 
      "version", 
      "onlyActive", 
      "withIgnored"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getReceivedInviteCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getReceivedInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ids"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getSentInviteCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getSentInvites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ids"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.getUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.isAcceptChainActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.InvitesManager"
}

### gui.prb_control.dispatcher.InvitesManager.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.onUserNamesReceived

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 765, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.resetUnreadCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.revokeInvite

- Kind: method
- Signature: (self, inviteID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inviteID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.InvitesManager.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.InvitesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/invites.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.JoinUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_JoinUnitCtx__slotIdx", 
    "_JoinUnitCtx__unitMgrID", 
    "getID", 
    "getRequestType", 
    "getSlotIdx"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.dispatcher.JoinUnitCtx.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.JoinUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.JoinUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.JoinUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.JoinUnitCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.JoinUnitCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/ctx.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher.ListenersCollection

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

### gui.prb_control.dispatcher.ListenersCollection._invokeListeners

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection._setListenerClass

- Kind: method
- Signature: (self, listenerClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.addMutualListeners

- Kind: method
- Signature: (self, mutualListeners)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.getListenersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.hasListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.ListenersCollection.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.ListenersCollection", 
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

### gui.prb_control.dispatcher.NotSupportedEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createActionsValidator", 
    "_goToHangar"
  ], 
  "bases": [
    "gui.prb_control.entities.base.entity.BasePrbEntity", 
    "gui.shared.utils.listeners_collection.IListenersCollection"
  ]
}

### gui.prb_control.dispatcher.NotSupportedEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.NotSupportedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/entity.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.NotSupportedEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.NotSupportedEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/entity.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PREBATTLE_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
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

### gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.getVehClassRestrictions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.getVehClassTags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.inVehClassLimit

- Kind: method
- Signature: (cls, search)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PREBATTLE_RESTRICTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "search"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/settings.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PlayerDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isCreator", 
    "isReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.addFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.clearFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getCtrlType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getCtrlTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getEnityID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.getFlagsToStrings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.hasFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.isForced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.removeFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbCtrlRequestCtx.setForced

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbCtrlRequestCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/ctx.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbStorageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "fini", 
    "init", 
    "onAvatarBecomePlayer", 
    "swap"
  ], 
  "bases": [
    "gui.prb_control.storages.local_storage.LocalStorage"
  ]
}

### gui.prb_control.dispatcher.PrbStorageDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbStorageDecorator.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbStorageDecorator.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbStorageDecorator.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.PrbStorageDecorator.swap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.PrbStorageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/storages/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.prb_control.dispatcher.SquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_SquadEntity__appLoader", 
    "_SquadEntity__clearCustomVehicleStates", 
    "_SquadEntity__resourceSplitter", 
    "_SquadEntity__showDefaultDialog", 
    "_buildPermissions", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_showUnitActionNames", 
    "_updateVehicleState", 
    "_vehicleStateCondition", 
    "canKeepMode", 
    "doSelectAction", 
    "fini", 
    "getSquadLevelBounds", 
    "hasLockedState", 
    "init", 
    "invalidateVehicleStates", 
    "isBalancedSquadEnabled", 
    "loadHangar", 
    "rejoin", 
    "setVehicle", 
    "showDialog", 
    "unit_onUnitRosterChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.entity.UnitEntity"
  ]
}

### gui.prb_control.dispatcher.SquadEntity._SquadEntity__clearCustomVehicleStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._SquadEntity__resourceSplitter

- Kind: method
- Signature: (self, resourceStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resourceStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._SquadEntity__showDefaultDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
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

### gui.prb_control.dispatcher.SquadEntity._buildPermissions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "roles", 
      "flags", 
      "isCurrentPlayer", 
      "isPlayerReady", 
      "hasLockedState"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.dispatcher.SquadEntity"
}

### gui.prb_control.dispatcher.SquadEntity._updateVehicleState

- Kind: method
- Signature: (self, vehicle, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity._vehicleStateCondition

- Kind: method
- Signature: (self, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "v"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.canKeepMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.getSquadLevelBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.hasLockedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.invalidateVehicleStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.rejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.setVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "meta", 
      "callback", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.SquadEntity.unit_onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher.SquadEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/squad/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### gui.prb_control.dispatcher._PrbControlLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_PrbControlLoader__autoNotifier", 
    "_PrbControlLoader__doStart", 
    "_PrbControlLoader__invitesManager", 
    "_PrbControlLoader__isEnabled", 
    "_PrbControlLoader__peripheriesHandler", 
    "_PrbControlLoader__prbDispatcher", 
    "_PrbControlLoader__removeDispatcher", 
    "_PrbControlLoader__storage", 
    "createBattleDispatcher", 
    "fini", 
    "getAutoInvitesNotifier", 
    "getDispatcher", 
    "getInvitesManager", 
    "getPeripheriesHandler", 
    "getStorage", 
    "init", 
    "isEnabled", 
    "onAccountBecomeNonPlayer", 
    "onAccountShowGUI", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "setEnabled"
  ], 
  "bases": [
    "skeletons.gui.prb_control.IPrbControlLoader"
  ]
}

### gui.prb_control.dispatcher._PrbControlLoader._PrbControlLoader__doStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader._PrbControlLoader__removeDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.createBattleDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.getAutoInvitesNotifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.getDispatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.getInvitesManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.getPeripheriesHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.getStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbControlLoader.setEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbControlLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrbPeripheriesHandler__doJoin", 
    "_PrbPeripheriesHandler__onJoinChainStopped", 
    "activate", 
    "fini", 
    "hasJoinAction", 
    "join", 
    "lobbyContext"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler._PrbPeripheriesHandler__doJoin

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler._PrbPeripheriesHandler__onJoinChainStopped

- Kind: method
- Signature: (self, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler.hasJoinAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PrbPeripheriesHandler.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PrbPeripheriesHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "ctx", 
      "postActions", 
      "finishActions"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "_PreBattleDispatcher__clear", 
    "_PreBattleDispatcher__leaveCallback", 
    "_PreBattleDispatcher__leaveLogic", 
    "_PreBattleDispatcher__onDoLeaveAction", 
    "_PreBattleDispatcher__onDoSelectAction", 
    "_PreBattleDispatcher__setDefault", 
    "_PreBattleDispatcher__setEntity", 
    "_PreBattleDispatcher__setLegacy", 
    "_PreBattleDispatcher__setPreQueue", 
    "_PreBattleDispatcher__setUnit", 
    "_PreBattleDispatcher__startListening", 
    "_PreBattleDispatcher__stopListening", 
    "_PreBattleDispatcher__unsetEntity", 
    "_PreBattleDispatcher__validateJoinOp", 
    "create", 
    "ctrl_onLegacyInited", 
    "ctrl_onLegacyIntroModeJoined", 
    "ctrl_onLegacyIntroModeLeft", 
    "ctrl_onPreQueueJoinFailure", 
    "ctrl_onPreQueueJoined", 
    "ctrl_onPreQueueLeft", 
    "ctrl_onUnitBrowserModeLeft", 
    "ctrl_onUnitCreationFailure", 
    "ctrl_onUnitIntroModeJoined", 
    "ctrl_onUnitIntroModeLeft", 
    "doAction", 
    "doLeaveAction", 
    "doSelectAction", 
    "eventsCache", 
    "gameSession", 
    "getControlFactories", 
    "getEntity", 
    "getFunctionalState", 
    "getGUIPermissions", 
    "getPlayerInfo", 
    "getPrevEntity", 
    "gs_onTillBanNotification", 
    "igrCtrl", 
    "igr_onRoomChange", 
    "isRequestInProcess", 
    "join", 
    "leave", 
    "notifyPrbEntitySwitched", 
    "pe_onArenaCreated", 
    "pe_onArenaJoinFailure", 
    "pe_onClientUpdated", 
    "pe_onKickedFromArena", 
    "pe_onKickedFromPrebattle", 
    "pe_onPrebattleAutoInvitesChanged", 
    "pe_onPrebattleInviteError", 
    "pe_onPrebattleJoinFailure", 
    "pe_onPrebattleJoined", 
    "pe_onPrebattleLeft", 
    "rc_onRentChange", 
    "rentals", 
    "restorePrevious", 
    "select", 
    "sendPrbRequest", 
    "start", 
    "stop", 
    "unitBrowser_onErrorReceived", 
    "unitMgr_onUnitErrorReceived", 
    "unitMgr_onUnitJoining", 
    "unitMgr_onUnitLeft", 
    "unitMgr_onUnitNotifyReceived", 
    "unitMgr_onUnitRestored", 
    "unlock", 
    "winbackCtrl"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "woEvents"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__leaveCallback

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "result", 
      "ctx", 
      "fadeCtx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__leaveLogic

- Kind: method
- Signature: (self, ctx, fadeCtx, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "fadeCtx", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__onDoLeaveAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__onDoSelectAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setLegacy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setPreQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setUnit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__unsetEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__validateJoinOp

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.create

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyIntroModeJoined

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyIntroModeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueJoined

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitBrowserModeLeft

- Kind: method
- Signature: (self, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitCreationFailure

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitIntroModeJoined

- Kind: method
- Signature: (self, prbType, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prbType", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitIntroModeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.doLeaveAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.doSelectAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.getControlFactories

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.getEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.getGUIPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.getPrevEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.gs_onTillBanNotification

- Kind: method
- Signature: (self, isPlayTimeBan, timeTillBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPlayTimeBan", 
      "timeTillBlock"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.igr_onRoomChange

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roomType", 
      "xpFactor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.isRequestInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.join

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.leave

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.notifyPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 592, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onClientUpdated

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onKickedFromPrebattle

- Kind: method
- Signature: (self, kickReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kickReason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleAutoInvitesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleInviteError

- Kind: method
- Signature: (self, inviteID, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "inviteID", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleJoined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.rc_onRentChange

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.restorePrevious

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.select

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.sendPrbRequest

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._PreBattleDispatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitBrowser_onErrorReceived

- Kind: method
- Signature: (self, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitErrorReceived

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "unitMgrID", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitJoining

- Kind: method
- Signature: (self, unitMgrID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "prbType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitLeft

- Kind: method
- Signature: (self, unitMgrID, isFinishedAssembling)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "isFinishedAssembling"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitNotifyReceived

- Kind: method
- Signature: (self, unitMgrID, notifyCode, notifyString, argsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "notifyCode", 
      "notifyString", 
      "argsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitRestored

- Kind: method
- Signature: (self, unitMgrID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unitMgrID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/dispatcher.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher._PreBattleDispatcher.unlock

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.dispatcher._PreBattleDispatcher", 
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

### gui.prb_control.dispatcher._RQ_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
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

### gui.prb_control.dispatcher._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.prb_control.dispatcher.adisp_async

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

### gui.prb_control.dispatcher.adisp_process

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

### gui.prb_control.dispatcher.dispatcherFadeWrapper

- Kind: function
- Signature: (func, fadeCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "fadeCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/common/fade_manager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.dispatcher.finiDevFunctional

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.dispatcher.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.prb_control.dispatcher.g_currentVehicle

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

### gui.prb_control.dispatcher.g_eventDispatcher

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

### gui.prb_control.dispatcher.g_playerEvents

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

### gui.prb_control.dispatcher.initDevFunctional

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier._AutoInvitesNotifier__doNotify (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier._AutoInvitesNotifier__pe_onPrbAutoInvitesChanged (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.getInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.getNotified (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.hasInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.start (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — DECLARES_METHOD → gui.prb_control.dispatcher.AutoInvitesNotifier.stop (Runtime class dictionary)
- gui.prb_control.dispatcher.AutoInvitesNotifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.createEntity (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.createEntry (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.createEntryByAction (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.createStateEntity (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.dispatcher.ControlFactoryComposite.get (Runtime class dictionary)
- gui.prb_control.dispatcher.ControlFactoryComposite — INHERITS → gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.dispatcher.CreatePrbEntityCtx — DECLARES_METHOD → gui.prb_control.dispatcher.CreatePrbEntityCtx.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.CreatePrbEntityCtx — DECLARES_METHOD → gui.prb_control.dispatcher.CreatePrbEntityCtx.getInitCtx (Runtime class dictionary)
- gui.prb_control.dispatcher.CreatePrbEntityCtx — INHERITS → gui.prb_control.entities.base.ctx.PrbCtrlRequestCtx (Runtime class __bases__)
- gui.prb_control.dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState._FunctionalState__getQueueTypeByPrbType (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.doLeaveToAcceptInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isInLegacy (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isInPreQueue (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isInSpecialPrebattle (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isInUnit (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isNavigationDisabled (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isQueueSelected (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — DECLARES_METHOD → gui.prb_control.dispatcher.FunctionalState.isReadyActionSupported (Runtime class dictionary)
- gui.prb_control.dispatcher.FunctionalState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getActions (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getCompensation (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getEvents (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getGroups (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getItemAction (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getRentAction (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.init (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.start (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.stop (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_METHOD → gui.prb_control.dispatcher.IEventsCache.update (Runtime class dictionary)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_PROPERTY → gui.prb_control.dispatcher.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_PROPERTY → gui.prb_control.dispatcher.IEventsCache.isStarted (Runtime property descriptor)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_PROPERTY → gui.prb_control.dispatcher.IEventsCache.prefetcher (Runtime property descriptor)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_PROPERTY → gui.prb_control.dispatcher.IEventsCache.questsProgress (Runtime property descriptor)
- gui.prb_control.dispatcher.IEventsCache — DECLARES_PROPERTY → gui.prb_control.dispatcher.IEventsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.dispatcher.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_METHOD → gui.prb_control.dispatcher.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isAdult (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.prb_control.dispatcher.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.dispatcher.IGlobalListener — DECLARES_METHOD → gui.prb_control.dispatcher.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.prb_control.dispatcher.IGlobalListener — DECLARES_METHOD → gui.prb_control.dispatcher.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.prb_control.dispatcher.IGlobalListener — DECLARES_METHOD → gui.prb_control.dispatcher.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.prb_control.dispatcher.IGlobalListener — DECLARES_METHOD → gui.prb_control.dispatcher.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.prb_control.dispatcher.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.prb_control.dispatcher.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.dispatcher.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.prb_control.dispatcher.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.prb_control.dispatcher.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.prb_control.dispatcher.IIGRController — DECLARES_METHOD → gui.prb_control.dispatcher.IIGRController.getRoomType (Runtime class dictionary)
- gui.prb_control.dispatcher.IIGRController — DECLARES_METHOD → gui.prb_control.dispatcher.IIGRController.getXPFactor (Runtime class dictionary)
- gui.prb_control.dispatcher.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_METHOD → gui.prb_control.dispatcher.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.dispatcher.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.dispatcher.ILobbyContext — DECLARES_PROPERTY → gui.prb_control.dispatcher.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.dispatcher.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.getAutoInvitesNotifier (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.getDispatcher (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.getInvitesManager (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.getPeripheriesHandler (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.getStorage (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.init (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.isEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.onDisconnected (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher.IPrbControlLoader.setEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IPrbControlLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.IRentalsController — DECLARES_METHOD → gui.prb_control.dispatcher.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.prb_control.dispatcher.IRentalsController — DECLARES_METHOD → gui.prb_control.dispatcher.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.prb_control.dispatcher.IRentalsController — DECLARES_METHOD → gui.prb_control.dispatcher.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.prb_control.dispatcher.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.getQuestType (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isFinished (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_METHOD → gui.prb_control.dispatcher.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.prb_control.dispatcher.IWinbackController — DECLARES_PROPERTY → gui.prb_control.dispatcher.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.prb_control.dispatcher.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__acceptInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__accept_onPostActionsStopped (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__clearAcceptChain (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__clearInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__initReceivedInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__isInviteSenderIgnored (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitationsChanged (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitesChanged (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onPrebattleInvitesStatus (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onSettingsChanged (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onUserActionReceived (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__onUsersListReceived (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshFriendInvitesAdd (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshFriendInvitesRemove (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshIgnoredInvitesAdd (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__refreshIgnoredInvitesRemove (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__updateNewPrebattleInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._InvitesManager__updateOldPrebattleInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._addInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._buildReceivedInvitesList (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._delInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._getNewInviteMaker (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._getOldInviteMaker (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._makeInviteID (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._rebuildInvitesLists (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager._updateInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.acceptInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.canDeclineInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.canRevokeInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.declineInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getReceivedInviteCount (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getReceivedInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getSentInviteCount (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getSentInvites (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.getUnreadCount (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.init (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.isInited (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.onUserNamesReceived (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.resetUnreadCount (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.revokeInvite (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_METHOD → gui.prb_control.dispatcher.InvitesManager.start (Runtime class dictionary)
- gui.prb_control.dispatcher.InvitesManager — DECLARES_PROPERTY → gui.prb_control.dispatcher.InvitesManager.isAcceptChainActive (Runtime property descriptor)
- gui.prb_control.dispatcher.InvitesManager — INHERITS → gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.prb_control.dispatcher.JoinUnitCtx — DECLARES_METHOD → gui.prb_control.dispatcher.JoinUnitCtx.getID (Runtime class dictionary)
- gui.prb_control.dispatcher.JoinUnitCtx — DECLARES_METHOD → gui.prb_control.dispatcher.JoinUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.dispatcher.JoinUnitCtx — DECLARES_METHOD → gui.prb_control.dispatcher.JoinUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.dispatcher.JoinUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection._invokeListeners (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection._setListenerClass (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.addListener (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.addMutualListeners (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.getListenersIterator (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.hasListener (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.removeListener (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.resume (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — DECLARES_METHOD → gui.prb_control.dispatcher.ListenersCollection.suspend (Runtime class dictionary)
- gui.prb_control.dispatcher.ListenersCollection — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.dispatcher.NotSupportedEntity — DECLARES_METHOD → gui.prb_control.dispatcher.NotSupportedEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.dispatcher.NotSupportedEntity — DECLARES_METHOD → gui.prb_control.dispatcher.NotSupportedEntity._goToHangar (Runtime class dictionary)
- gui.prb_control.dispatcher.NotSupportedEntity — INHERITS → gui.prb_control.entities.base.entity.BasePrbEntity (Runtime class __bases__)
- gui.prb_control.dispatcher.NotSupportedEntity — INHERITS → gui.shared.utils.listeners_collection.IListenersCollection (Runtime class __bases__)
- gui.prb_control.dispatcher.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.getVehClassRestrictions (Runtime class dictionary)
- gui.prb_control.dispatcher.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.getVehClassTags (Runtime class dictionary)
- gui.prb_control.dispatcher.PREBATTLE_RESTRICTION — DECLARES_METHOD → gui.prb_control.dispatcher.PREBATTLE_RESTRICTION.inVehClassLimit (Runtime class dictionary)
- gui.prb_control.dispatcher.PREBATTLE_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.PlayerDecorator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.addFlags (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.clearFlags (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getCtrlType (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getCtrlTypeName (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getEnityID (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getEntityType (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getFlags (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.getFlagsToStrings (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.hasFlags (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.isForced (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.removeFlags (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — DECLARES_METHOD → gui.prb_control.dispatcher.PrbCtrlRequestCtx.setForced (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbCtrlRequestCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.prb_control.dispatcher.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.dispatcher.PrbStorageDecorator.clear (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.dispatcher.PrbStorageDecorator.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.dispatcher.PrbStorageDecorator.init (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.dispatcher.PrbStorageDecorator.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbStorageDecorator — DECLARES_METHOD → gui.prb_control.dispatcher.PrbStorageDecorator.swap (Runtime class dictionary)
- gui.prb_control.dispatcher.PrbStorageDecorator — INHERITS → gui.prb_control.storages.local_storage.LocalStorage (Runtime class __bases__)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._SquadEntity__clearCustomVehicleStates (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._SquadEntity__resourceSplitter (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._SquadEntity__showDefaultDialog (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._buildPermissions (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._createActionsHandler (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._createActionsValidator (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._updateVehicleState (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity._vehicleStateCondition (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.canKeepMode (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.doSelectAction (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.fini (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.getSquadLevelBounds (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.hasLockedState (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.init (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.invalidateVehicleStates (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.isBalancedSquadEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.loadHangar (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.rejoin (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.setVehicle (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.showDialog (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_METHOD → gui.prb_control.dispatcher.SquadEntity.unit_onUnitRosterChanged (Runtime class dictionary)
- gui.prb_control.dispatcher.SquadEntity — DECLARES_PROPERTY → gui.prb_control.dispatcher.SquadEntity._showUnitActionNames (Runtime property descriptor)
- gui.prb_control.dispatcher.SquadEntity — INHERITS → gui.prb_control.entities.base.unit.entity.UnitEntity (Runtime class __bases__)
- gui.prb_control.dispatcher._CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader._PrbControlLoader__doStart (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader._PrbControlLoader__removeDispatcher (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.createBattleDispatcher (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.fini (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.getAutoInvitesNotifier (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.getDispatcher (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.getInvitesManager (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.getPeripheriesHandler (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.getStorage (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.init (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.isEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.onAvatarBecomePlayer (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.onDisconnected (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — DECLARES_METHOD → gui.prb_control.dispatcher._PrbControlLoader.setEnabled (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbControlLoader — INHERITS → skeletons.gui.prb_control.IPrbControlLoader (Runtime class __bases__)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler._PrbPeripheriesHandler__doJoin (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler._PrbPeripheriesHandler__onJoinChainStopped (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler.activate (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler.fini (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler.hasJoinAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — DECLARES_METHOD → gui.prb_control.dispatcher._PrbPeripheriesHandler.join (Runtime class dictionary)
- gui.prb_control.dispatcher._PrbPeripheriesHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__clear (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__leaveCallback (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__leaveLogic (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__onDoLeaveAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__onDoSelectAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setDefault (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setEntity (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setLegacy (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setPreQueue (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__setUnit (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__startListening (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__stopListening (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__unsetEntity (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher._PreBattleDispatcher__validateJoinOp (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.create (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyInited (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyIntroModeJoined (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onLegacyIntroModeLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueJoinFailure (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueJoined (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onPreQueueLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitBrowserModeLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitCreationFailure (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitIntroModeJoined (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.ctrl_onUnitIntroModeLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.doAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.doLeaveAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.doSelectAction (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getControlFactories (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getEntity (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getFunctionalState (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getGUIPermissions (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getPlayerInfo (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.getPrevEntity (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.gs_onTillBanNotification (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.igr_onRoomChange (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.isRequestInProcess (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.join (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.leave (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.notifyPrbEntitySwitched (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onArenaCreated (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onArenaJoinFailure (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onClientUpdated (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onKickedFromArena (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onKickedFromPrebattle (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleAutoInvitesChanged (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleInviteError (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleJoinFailure (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleJoined (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.pe_onPrebattleLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.rc_onRentChange (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.restorePrevious (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.select (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.sendPrbRequest (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.start (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.stop (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitBrowser_onErrorReceived (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitErrorReceived (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitJoining (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitLeft (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitNotifyReceived (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unitMgr_onUnitRestored (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — DECLARES_METHOD → gui.prb_control.dispatcher._PreBattleDispatcher.unlock (Runtime class dictionary)
- gui.prb_control.dispatcher._PreBattleDispatcher — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.prb_control.dispatcher._RQ_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.prb_control.dispatcher — EXPOSES_RUNTIME_INSTANCE → gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- gui.prb_control.dispatcher — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → gui.prb_control.formatters.messages (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → gui.shared.actions (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → time (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → types (Runtime module namespace reference)
- gui.prb_control.dispatcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:42Z | runtime_introspection | Read-only REPL inventory: 404 symbols and 409 relationships.
