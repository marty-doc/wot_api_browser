# gui.impl.lobby.live_ops_web_events.browser_view runtime API

- Module: gui.impl.lobby.live_ops_web_events.browser_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:48Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### gui.impl.lobby.live_ops_web_events.browser_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BrowserView", 
    "CloseWindowWebApi", 
    "IEventsCache", 
    "ILiveOpsWebEventsController", 
    "InjectComponentAdaptor", 
    "LiveOpsWebEventsBrowserView", 
    "LiveOpsWebEventsInjectView", 
    "LiveOpsWebEventsViewMeta", 
    "LiveOpsWebEventsWebApi", 
    "R", 
    "RequestWebApi", 
    "UtilWebApi", 
    "ViewFlags", 
    "createWebHandlers", 
    "dependency", 
    "makeSettings", 
    "webApiCollection"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_BrowserView__appLoader", 
    "_BrowserView__closedByUser", 
    "_BrowserView__forceClosed", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__onBrowserObtained", 
    "_BrowserView__onClose", 
    "_BrowserView__savedBackAlpha", 
    "_BrowserView__settings", 
    "_BrowserView__setupBrowser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "onCloseView"
  ], 
  "bases": [
    "gui.impl.common.browser.Browser"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__initSoundSpace

- Kind: method
- Signature: (cls, soundSpaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "soundSpaceID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onBrowserObtained

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__setupBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.BrowserView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache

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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache", 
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

### gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor"
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LiveOpsWebEventsBrowserView__liveOpsWebEventsController", 
    "_LiveOpsWebEventsBrowserView__markVisited", 
    "_LiveOpsWebEventsBrowserView__returnCallback", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.common.browser_view.BrowserView"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__markVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__returnCallback

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeInjectView", 
    "markVisited"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView.markVisited

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.shop.ShopWebApiMixin"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.request.access_token.AccessTokenWebApiMixin", 
    "web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin", 
    "web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin", 
    "web.web_client_api.request.settings.SettingsWebApiMixin", 
    "web.web_client_api.request.spa_id.SpaIdWebApiMixin", 
    "web.web_client_api.request.wgni_token.WgniTokenWebApiMixin"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_utilFini", 
    "getHandlers", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.util.UtilWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin", 
    "web.web_client_api.ui.waiting.WaitingWebApiMixin"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi._utilFini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.createWebHandlers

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
    "filename": "scripts/client/gui/impl/lobby/live_ops_web_events/browser_view.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.makeSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "url", 
      "webHandlers", 
      "isClosable", 
      "useSpecialKeys", 
      "allowRightClick", 
      "viewFlags", 
      "restoreBackground", 
      "waitingMessageID", 
      "disabledKeys", 
      "soundSpaceID", 
      "returnClb"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "False", 
      "False", 
      "4128", 
      "False", 
      "0", 
      "<default:__builtin__.tuple>", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/browser_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.live_ops_web_events.browser_view.webApiCollection

- Kind: function
- Signature: (*apiProviders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 630, 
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

- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onBrowserObtained (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__onClose (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._BrowserView__setupBrowser (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._finalize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._initialize (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.BrowserView.onCloseView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.BrowserView — INHERITS → gui.impl.common.browser.Browser (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.CloseWindowWebApi — INHERITS → web.web_client_api.ui.browser.CloseBrowserWindowWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._dispose (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._populate (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — DECLARES_PROPERTY → gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor._injectView (Runtime property descriptor)
- gui.impl.lobby.live_ops_web_events.browser_view.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__markVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._LiveOpsWebEventsBrowserView__returnCallback (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView._onLoading (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsBrowserView — INHERITS → gui.impl.lobby.common.browser_view.BrowserView (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView.markVisited (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView — INHERITS → gui.Scaleform.daapi.view.meta.LiveOpsWebEventsViewMeta.LiveOpsWebEventsViewMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsInjectView — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.LiveOpsWebEventsWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.access_token.AccessTokenWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.graphics_settings.GraphicsSettingsWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.reactive_communication.ReactiveCommunicationConfigWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.settings.SettingsWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.spa_id.SpaIdWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.RequestWebApi — INHERITS → web.web_client_api.request.wgni_token.WgniTokenWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi._utilFini (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi.getHandlers (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi — INHERITS → web.web_client_api.ui.util.UtilWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.UtilWebApi — INHERITS → web.web_client_api.ui.waiting.WaitingWebApiMixin (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.live_ops_web_events.browser_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.live_ops_web_events.browser_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:48Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 128 relationships.
