# gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:28Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "AttachmentsPreviewFeature", 
    "ChallengeDifficulties", 
    "ChallengeMainRewardTypes", 
    "ChallengeMissions", 
    "ChallengeMissionsTab", 
    "ChallengesMissions", 
    "ChallengesPack", 
    "ChallengesRestartTooltip", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IChallengesController", 
    "ICustomizationService", 
    "IItemsCache", 
    "Money", 
    "R", 
    "UpdateChildrenMixin", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "findFirst", 
    "first", 
    "getPurchaseGoldForCredits", 
    "getSettings", 
    "getSuitableVehicles", 
    "getVehicleCDForStyle", 
    "replaceNoneKwargsModel", 
    "selectVehicleInHangar", 
    "setSettings", 
    "setVisitedChallenge", 
    "showAttachmentsSetPreview", 
    "showBuyGoldForBundle", 
    "showExchangeCurrencyWindowModal", 
    "showStylePreview", 
    "showVehicleHubOverview", 
    "typing", 
    "updateChallengeModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_PASS", 
    "CHALLENGES", 
    "OPEN_BUNDLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "CREDITS", 
    "CREW_MEMBER", 
    "CRYSTAL", 
    "EMPTY", 
    "EQUIP_COIN", 
    "FREE_XP", 
    "GOLD", 
    "IMPROVED_EQUIPMENT", 
    "STYLE_2D", 
    "STYLE_3D", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "challenges_common._Enum"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACTION_ACTIVATE", 
    "ACTION_RESTART", 
    "ACTION_SURRENDER", 
    "_initialize", 
    "getActiveChallengeID", 
    "getChallengesPacks", 
    "getChallengesPacksType", 
    "getEnabled", 
    "getIsSuitableVehicles", 
    "getSelectedChallengeExpireTime", 
    "getSelectedChallengeID", 
    "onAction", 
    "onSelectChallenge", 
    "openPreview", 
    "setActiveChallengeID", 
    "setChallengesPacks", 
    "setEnabled", 
    "setIsSuitableVehicles", 
    "setSelectedChallengeExpireTime", 
    "setSelectedChallengeID"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenge_missions.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHALLENGES_BUNDLE_ANIMATION_SHOWN", 
    "CHALLENGES_BUNDLE_SHOWN", 
    "CHALLENGES_INFO_SHOWN", 
    "SETTINGS", 
    "VISITED_CHALLENGES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getChallenges", 
    "getChallengesType", 
    "getComplexity", 
    "setChallenges", 
    "setComplexity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/hub/tabs/challenge_missions/challenges_pack.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/challenges_restart_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challenge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "isFree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/challenges.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent", 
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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.args2params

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getPurchaseGoldForCredits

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSettings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getSuitableVehicles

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.getVehicleCDForStyle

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.selectVehicleInHangar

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

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setSettings

- Kind: function
- Signature: (settingName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.setVisitedChallenge

- Kind: function
- Signature: (challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showAttachmentsSetPreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "setTokenID", 
      "feature"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 3204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showBuyGoldForBundle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fullPrice", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showExchangeCurrencyWindowModal

- Kind: function
- Signature: (**ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showStylePreview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehCD", 
      "style", 
      "descr", 
      "backCallback"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1547, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.showVehicleHubOverview

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "intCD", 
      "vehicleStrCD", 
      "style", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.updateChallengeModel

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

- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.AttachmentsPreviewFeature — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeDifficulties — INHERITS → challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMainRewardTypes — INHERITS → challenges_common._Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__chooseSelectedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailability (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__getAvailableChallengesIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSelectedChallengeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__openPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__setVisitedChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallengePack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._ChallengeMissionsTab__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.selectedChallenge (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissionsTab — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getChallengesPacksType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.getSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setActiveChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setChallengesPacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setIsSuitableVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeExpireTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions.setSelectedChallengeID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengeMissions — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesMissions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getChallengesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.getComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack.setComplexity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesPack — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ChallengesRestartTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.apply (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.copy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.get (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.items (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.credits (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money.gold (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.challenges.challenge_missions_tab — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:28Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 205 relationships.
