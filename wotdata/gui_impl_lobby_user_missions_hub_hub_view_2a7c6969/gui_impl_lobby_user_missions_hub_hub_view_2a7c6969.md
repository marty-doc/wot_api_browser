# gui.impl.lobby.user_missions.hub.hub_view runtime API

- Module: gui.impl.lobby.user_missions.hub.hub_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:20Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.hub_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BasicMissionsTab", 
    "ChallengeMissionsTab", 
    "DailyTabs", 
    "EVENT_BUS_SCOPE", 
    "HubView", 
    "HubViewModel", 
    "IWinbackController", 
    "OrderedDict", 
    "R", 
    "TABS", 
    "TabId", 
    "TabModel", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "Winback", 
    "absolute_import", 
    "collectDynamicUmgIntroPresenters", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getWinbackSetting", 
    "setWinbackSetting", 
    "showWinbackIntroView", 
    "typing", 
    "umgConfigSchema"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BasicMissionsTab__isCampaignActive", 
    "_BasicMissionsTab__isCampaignCompleted", 
    "_BasicMissionsTab__isCampaignEnabled", 
    "_BasicMissionsTab__isCampaignStarted", 
    "_BasicMissionsTab__isPMOperationDisabled", 
    "_BasicMissionsTab__onCacheSyncCompleted", 
    "_BasicMissionsTab__onConfigModelUpdated", 
    "_BasicMissionsTab__onInventoryCacheSyncCompleted", 
    "_BasicMissionsTab__onServerSettingsChanged", 
    "_BasicMissionsTab__onVehiclesInventorySyncCompleted", 
    "_BasicMissionsTab__updatePersonalMissionSection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "_updateDailyBlockStatus", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignActive

- Kind: method
- Signature: (self, branchNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._updateDailyBlockStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/basic/basic_missions_tab.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_ChallengeMissionsTab__challenges", 
    "_ChallengeMissionsTab__chooseSelectedChallenge", 
    "_ChallengeMissionsTab__customizationService", 
    "_ChallengeMissionsTab__getAvailability", 
    "_ChallengeMissionsTab__getAvailableChallengesIDs", 
    "_ChallengeMissionsTab__itemsCache", 
    "_ChallengeMissionsTab__onAction", 
    "_ChallengeMissionsTab__onMoneyUpdated", 
    "_ChallengeMissionsTab__onSelectedChallengeChanged", 
    "_ChallengeMissionsTab__onSettingsChanged", 
    "_ChallengeMissionsTab__onVehiclesSyncCompleted", 
    "_ChallengeMissionsTab__openPreview", 
    "_ChallengeMissionsTab__setVisitedChallenge", 
    "_ChallengeMissionsTab__updateChallengePack", 
    "_ChallengeMissionsTab__updateChallenges", 
    "_ChallengeMissionsTab__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "selectedChallenge", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__openPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "difficulty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.selectedChallenge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/tabs/challenges/challenge_missions_tab.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.hub_view.DailyTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.user_missions.hub.hub_view.HubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_HubView__changeTab", 
    "_HubView__createTab", 
    "_HubView__isWinbackIntroShown", 
    "_HubView__onConfigModelUpdated", 
    "_HubView__onContentLayoutChanged", 
    "_HubView__onTabChange", 
    "_HubView__onTransitionToMission", 
    "_HubView__showWinbackIntroScreen", 
    "_HubView__update", 
    "_HubView__updateTab", 
    "_HubView__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoaded", 
    "_updateTabs", 
    "getTabView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__changeTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabID", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__createTab

- Kind: method
- Signature: (self, tabID, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabID", 
      "title"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__isWinbackIntroShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onContentLayoutChanged

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTabChange

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTransitionToMission

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__showWinbackIntroScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__updateTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabID", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView._updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView.getTabView

- Kind: method
- Signature: (self, tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/hub_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubView"
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getCurrentTabId", 
    "getTabsList", 
    "getTabsListType", 
    "onContentLayoutChanged", 
    "onTabChange", 
    "setCurrentTabId", 
    "setTabsList"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getCurrentTabId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setCurrentTabId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setTabsList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.HubViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/hub_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController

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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController", 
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

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.IWinbackController"
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TABS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

### gui.impl.lobby.user_missions.hub.hub_view.TabId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.TabId._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabId", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/tab_id.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getTitle", 
    "setId", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tab_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tab_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tab_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tab_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.TabModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.TabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tab_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hub/update_children_mixin.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.UserMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.hub_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_SELECTOR_SETTINGS_BULLET_SHOWN", 
    "COMPLETED_STARTING_QUEST_COUNT", 
    "INTRO_SHOWN", 
    "WINBACK_SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.hub_view.collectDynamicUmgIntroPresenters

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.g_playerEvents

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

### gui.impl.lobby.user_missions.hub.hub_view.getWinbackSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/winback/winback_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.setWinbackSetting

- Kind: function
- Signature: (settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/winback/winback_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.hub_view.showWinbackIntroView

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isCampaignStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab._updateDailyBlockStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.BasicMissionsTab — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__openPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._ChallengeMissionsTab__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.selectedChallenge (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ChallengeMissionsTab — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.DailyTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.getTabsListType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setCurrentTabId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubViewModel.setTabsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__changeTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__createTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__isWinbackIntroShown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onContentLayoutChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__onTransitionToMission (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__showWinbackIntroScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._HubView__updateTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.HubView.getTabView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.HubView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.HubView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.TabId — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabId — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabModel.getId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabModel.setId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.TabModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.TabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.UserMissionsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.hub_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.hub_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.hub_view — EXPOSES_RUNTIME_INSTANCE → BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.hub_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.hub_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.hub_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:20Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 142 relationships.
