# gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:53Z
- Symbols: 211
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ActualPrice", 
    "Currency", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "IHeroTankController", 
    "ILootBoxSystemController", 
    "IRestoreController", 
    "ITradeInController", 
    "IWalletController", 
    "ResearchPurchaseModel", 
    "ResearchPurchaseSubPresenter", 
    "SubPresenterBase", 
    "URLMacros", 
    "VehicleBuyEvent", 
    "absolute_import", 
    "adisp_process", 
    "args2params", 
    "dependency", 
    "events", 
    "factory", 
    "g_eventBus", 
    "g_techTreeDP", 
    "getPriceTypeAndValue", 
    "selectVehicleInHangar", 
    "showBlueprintView", 
    "showLootBoxBuyWindow", 
    "showLootBoxEntry", 
    "showShop", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ActualPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BUY_PRICE", 
    "RENT_PRICE", 
    "RESTORE_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache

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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getCurrentFromBoxes", 
    "getCurrentRelatedURL", 
    "getCurrentShopUrl", 
    "getCurrentTankCD", 
    "getCurrentTankCrew", 
    "getCurrentTankStyleId", 
    "getCurrentVehicleName", 
    "getRandomTankCD", 
    "isEnabled", 
    "onInteractive", 
    "onUpdated", 
    "setDebugTankCD", 
    "setEnabled", 
    "setInteractive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentFromBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentRelatedURL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentShopUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankStyleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getRandomTankCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setDebugTankCD

- Kind: method
- Signature: (self, debugTankCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "debugTankCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setInteractive

- Kind: method
- Signature: (self, interactive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "interactive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getDismissedTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getMaxTankmenBufferLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenBeingDeleted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newTankmenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenDeletedBySelling

- Kind: method
- Signature: (self, *vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.addTradeInPriceIfNeeded

- Kind: method
- Signature: (self, vehicle, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getPossibleVehiclesToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToSell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInDiscounts

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInPrice

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToBuy

- Kind: method
- Signature: (self, respectSelectedVehicleToSell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToSell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToSell

- Kind: method
- Signature: (self, respectSelectedVehicleToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respectSelectedVehicleToBuy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.hasAvailableOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToBuy

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1047, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToSell

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.validatePossibleVehicleToBuy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "ACTION_DESC_NOT_ENOUGH_CREDITS", 
    "ACTION_DESC_NOT_ENOUGH_XP", 
    "ACTION_DESC_PARENT_MODULE_IS_LOCKED", 
    "ACTION_DESC_RESTORE_REQUESTED", 
    "ACTION_DESC_WALLET_UNAVAILABLE", 
    "ACTION_IN_GARAGE", 
    "ACTION_PURCHASE", 
    "ACTION_PURCHASE_CAN_VIEW_IN_GARAGE", 
    "ACTION_PURCHASE_LOOTBOX", 
    "ACTION_PURCHASE_SHOP", 
    "ACTION_READY_FOR_TRADE_IN", 
    "ACTION_RESEARCH", 
    "ACTION_RESTORE", 
    "ACTION_STATE_DISABLED", 
    "ACTION_STATE_ENABLED", 
    "ACTION_TO_LOOTBOX", 
    "_initialize", 
    "getAction", 
    "getActionState", 
    "getActionStateReason", 
    "getBlueprintFragments", 
    "getBlueprintTotal", 
    "getCanTradeIn", 
    "getCombatXp", 
    "getCooldownTimeLeft", 
    "getCurrency", 
    "getElite", 
    "getFreeXp", 
    "getNotInShopVehicle", 
    "getOldPrice", 
    "getPremium", 
    "getPrice", 
    "getPriceDiscount", 
    "getPromoFinishTime", 
    "getPromoTitle", 
    "getTimeLeft", 
    "onAction", 
    "onBlueprint", 
    "setAction", 
    "setActionState", 
    "setActionStateReason", 
    "setBlueprintFragments", 
    "setBlueprintTotal", 
    "setCanTradeIn", 
    "setCombatXp", 
    "setCooldownTimeLeft", 
    "setCurrency", 
    "setElite", 
    "setFreeXp", 
    "setNotInShopVehicle", 
    "setOldPrice", 
    "setPremium", 
    "setPrice", 
    "setPriceDiscount", 
    "setPromoFinishTime", 
    "setPromoTitle", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionStateReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintFragments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintTotal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCanTradeIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCombatXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getFreeXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getNotInShopVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getOldPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPriceDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setAction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionStateReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintFragments

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintTotal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCanTradeIn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCombatXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCooldownTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setFreeXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setNotInShopVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setOldPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPriceDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoFinishTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/research_purchase_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_ResearchPurchaseSubPresenter__fillResearchPurchase", 
    "_ResearchPurchaseSubPresenter__fillViewModel", 
    "_ResearchPurchaseSubPresenter__isHeroTank", 
    "_ResearchPurchaseSubPresenter__onAction", 
    "_ResearchPurchaseSubPresenter__onLBStatusChanged", 
    "_ResearchPurchaseSubPresenter__onRestoreChanged", 
    "_ResearchPurchaseSubPresenter__onShowBlueprint", 
    "_ResearchPurchaseSubPresenter__onSyncCompleted", 
    "_ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected", 
    "_ResearchPurchaseSubPresenter__onWalletStatusChanged", 
    "_ResearchPurchaseSubPresenter__promo", 
    "_ResearchPurchaseSubPresenter__purchaseHeroTank", 
    "_ResearchPurchaseSubPresenter__setActionState", 
    "_eventsCache", 
    "_getEvents", 
    "_getListeners", 
    "_heroTanks", 
    "_lootBoxesCtrl", 
    "_restores", 
    "_tradeIn", 
    "_wallet", 
    "initialize", 
    "setVehicleHubCtx", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState

- Kind: method
- Signature: (self, actionState, actionStateReason, veh, vehPrice, currency, money, shop, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "actionState", 
      "actionStateReason", 
      "veh", 
      "vehPrice", 
      "currency", 
      "money", 
      "shop", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/research_purchase_sub_presenter.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SubPresenterBase__vhCtx", 
    "_itemsCache", 
    "currentVehicle", 
    "initialize", 
    "setVehicleHubCtx", 
    "vehicleHubCtx"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.currentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.initialize

- Kind: method
- Signature: (self, vhCtx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.setVehicleHubCtx

- Kind: method
- Signature: (self, vhCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vhCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/sub_presenter_base.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.vehicleHubCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.VehicleBuyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.adisp_process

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

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.getPriceTypeAndValue

- Kind: function
- Signature: (item, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.selectVehicleInHangar

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemCD", 
      "loadHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showBlueprintView

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showLootBoxBuyWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showLootBoxEntry

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.showShop

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ActualPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentFromBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentRelatedURL (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentShopUrl (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankCrew (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentTankStyleId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getCurrentVehicleName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.getRandomTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setDebugTankCD (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController.setInteractive (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IHeroTankController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IRestoreController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getConfig (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ITradeInController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getActionStateReason (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintFragments (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getBlueprintTotal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCanTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCombatXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCooldownTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getFreeXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getNotInShopVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getOldPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoFinishTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getPromoTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setActionStateReason (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintFragments (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setBlueprintTotal (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCanTradeIn (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCombatXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCooldownTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setElite (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setFreeXp (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setNotInShopVehicle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setOldPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPremium (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPrice (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoFinishTime (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setPromoTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillResearchPurchase (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onAction (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onLBStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onRestoreChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onShowBlueprint (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onTradeInVehicleToSellSelected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__purchaseHeroTank (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__setActionState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__isHeroTank (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter._ResearchPurchaseSubPresenter__promo (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.ResearchPurchaseSubPresenter — INHERITS → gui.impl.lobby.vehicle_hub.sub_presenters.sub_presenter_base.SubPresenterBase (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.setVehicleHubCtx (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase.vehicleHubCtx (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.SubPresenterBase — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.clear (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.hasMarcos (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros.parse (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter.VehicleBuyEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.research_purchase_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:53Z | runtime_introspection | Read-only REPL inventory: 211 symbols and 206 relationships.
