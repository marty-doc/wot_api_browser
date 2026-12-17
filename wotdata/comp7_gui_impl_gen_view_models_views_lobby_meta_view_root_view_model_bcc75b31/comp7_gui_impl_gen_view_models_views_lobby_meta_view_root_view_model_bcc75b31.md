# comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model runtime API

- Module: comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:55:24Z
- Symbols: 220
- Resources: 0

## Runtime symbols

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ClaimRewardsModel", 
    "LeaderboardModel", 
    "MetaRootViews", 
    "ProgressionModel", 
    "RankRewardsModel", 
    "RootViewModel", 
    "ScheduleInfoModel", 
    "ShopModel", 
    "SidebarModel", 
    "ViewModel", 
    "WeeklyQuestsModel", 
    "YearlyRewardsModel", 
    "YearlyStatisticsModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "getRewardsCount", 
    "onGoToRewardSelection", 
    "setIsDisabled", 
    "setRewardsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.getRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.setRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/claim_rewards_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "DEFAULT_POSITION", 
    "PAGE_SIZE", 
    "_initialize", 
    "getFrom", 
    "getIsLoading", 
    "getItems", 
    "getItemsType", 
    "getLastBestUserPosition", 
    "getLeaderboardUpdateTimestamp", 
    "getOwnSpaID", 
    "getPersonalBattlesCount", 
    "getPersonalPosition", 
    "getPersonalScore", 
    "getRecordsCount", 
    "getState", 
    "getTableRecords", 
    "getTopPercentage", 
    "onRefresh", 
    "setFrom", 
    "setIsLoading", 
    "setItems", 
    "setLastBestUserPosition", 
    "setLeaderboardUpdateTimestamp", 
    "setOwnSpaID", 
    "setPersonalBattlesCount", 
    "setPersonalPosition", 
    "setPersonalScore", 
    "setRecordsCount", 
    "setState", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getIsLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getLastBestUserPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getOwnSpaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getRecordsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setIsLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setLastBestUserPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setOwnSpaID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalBattlesCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setRecordsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/leaderboard_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.MetaRootViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "DEFAULT_SELECTED_DAY", 
    "_initialize", 
    "getCurrentDayIndex", 
    "getCurrentScore", 
    "getCustomizationTasks", 
    "getCustomizationTasksType", 
    "getIsLastBestUserPointsValueLoading", 
    "getIsStatisticsLoading", 
    "getItems", 
    "getItemsType", 
    "getLastBestUserPointsValue", 
    "getLeaderboardUpdateTimestamp", 
    "getPageState", 
    "getQualificationModelType", 
    "getRankInactivityCount", 
    "getSeasonStatisticsModelType", 
    "getSelectedDayIndex", 
    "getStatisticsByDay", 
    "getStatisticsByDayType", 
    "getStatisticsMode", 
    "getStatisticsUpdateTimestamp", 
    "getTopVehiclesStatistics", 
    "getTopVehiclesStatisticsType", 
    "onCustomizationProgressShown", 
    "onOpenCustomization", 
    "onOpenVehicleStats", 
    "onRefresh", 
    "onSelectDay", 
    "qualificationModel", 
    "seasonStatisticsModel", 
    "setCurrentDayIndex", 
    "setCurrentScore", 
    "setCustomizationTasks", 
    "setIsLastBestUserPointsValueLoading", 
    "setIsStatisticsLoading", 
    "setItems", 
    "setLastBestUserPointsValue", 
    "setLeaderboardUpdateTimestamp", 
    "setPageState", 
    "setRankInactivityCount", 
    "setSelectedDayIndex", 
    "setStatisticsByDay", 
    "setStatisticsMode", 
    "setStatisticsUpdateTimestamp", 
    "setTopVehiclesStatistics"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCurrentDayIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCustomizationTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCustomizationTasksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getIsLastBestUserPointsValueLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getIsStatisticsLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getLastBestUserPointsValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getPageState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getRankInactivityCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getSeasonStatisticsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getSelectedDayIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsByDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsByDayType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getTopVehiclesStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getTopVehiclesStatisticsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.seasonStatisticsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCurrentDayIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCustomizationTasks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setIsLastBestUserPointsValueLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setIsStatisticsLoading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setLastBestUserPointsValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setLeaderboardUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setPageState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setRankInactivityCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setSelectedDayIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsByDay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsUpdateTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setTopVehiclesStatistics

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/progression_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_ITEM_INDEX", 
    "_initialize", 
    "getInitialItemIndex", 
    "getItems", 
    "getItemsType", 
    "getQualificationModelType", 
    "onPreviewOpen", 
    "qualificationModel", 
    "setInitialItemIndex", 
    "setItems"
  ], 
  "bases": [
    "comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getInitialItemIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.setInitialItemIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/rank_rewards_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "claimRewardsModel", 
    "getClaimRewardsModelType", 
    "getLeaderboardModelType", 
    "getPageViewId", 
    "getProgressionModelType", 
    "getRankRewardsModelType", 
    "getScheduleInfoType", 
    "getShopModelType", 
    "getSidebarType", 
    "getWeeklyQuestsModelType", 
    "getYearlyRewardsModelType", 
    "getYearlyStatisticsModelType", 
    "leaderboardModel", 
    "onClose", 
    "progressionModel", 
    "rankRewardsModel", 
    "scheduleInfo", 
    "setPageViewId", 
    "shopModel", 
    "sidebar", 
    "weeklyQuestsModel", 
    "yearlyRewardsModel", 
    "yearlyStatisticsModel"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.claimRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getClaimRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getLeaderboardModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getPageViewId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getRankRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getScheduleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getShopModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getSidebarType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getWeeklyQuestsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getYearlyRewardsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getYearlyStatisticsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.leaderboardModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.rankRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.scheduleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.setPageViewId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/root_view_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.shopModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.sidebar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.weeklyQuestsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.yearlyRewardsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.yearlyStatisticsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getSeasonType", 
    "getTooltipId", 
    "getYearType", 
    "season", 
    "setTooltipId", 
    "year"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/schedule_info_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getSeasonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/schedule_info_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/schedule_info_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getYearType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/schedule_info_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/schedule_info_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.year

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel"
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getCurrentRank", 
    "getIsVehiclesCompareEnabled", 
    "getMaxAchievedRank", 
    "getProducts", 
    "getProductsType", 
    "getRankDiscounts", 
    "getRankDiscountsType", 
    "getSelectedProductId", 
    "getShopState", 
    "getVehicleCompareTooltipId", 
    "onAddToVehicleCompare", 
    "onGoToCustomization", 
    "onGoToHangar", 
    "onGoToPreview", 
    "onMouseOver3dScene", 
    "onMoveSpace", 
    "onProductPurchase", 
    "onProductRestore", 
    "onProductSeen", 
    "onProductSelect", 
    "setCurrentRank", 
    "setIsVehiclesCompareEnabled", 
    "setMaxAchievedRank", 
    "setProducts", 
    "setRankDiscounts", 
    "setSelectedProductId", 
    "setShopState", 
    "setVehicleCompareTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getIsVehiclesCompareEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getMaxAchievedRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getProducts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getProductsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getRankDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getRankDiscountsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getSelectedProductId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getShopState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getVehicleCompareTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setCurrentRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setIsVehiclesCompareEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setMaxAchievedRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setProducts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setRankDiscounts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setSelectedProductId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setShopState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setVehicleCompareTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/shop_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "getItemsType", 
    "onSideBarTabChange", 
    "setItems"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/sidebar_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/sidebar_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.getItemsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/sidebar_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/sidebar_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "QUESTS_PER_WEEK", 
    "_initialize", 
    "getChoiceRewardState", 
    "getPreviousQuestsPassed", 
    "getProgressPoints", 
    "getProgressPointsType", 
    "getQuestCards", 
    "getQuestCardsType", 
    "getQuestsPassed", 
    "getTimeToNewQuests", 
    "onAnimationEnd", 
    "onAnimationStart", 
    "onGoToRewardsSelection", 
    "setChoiceRewardState", 
    "setPreviousQuestsPassed", 
    "setProgressPoints", 
    "setQuestCards", 
    "setQuestsPassed", 
    "setTimeToNewQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getChoiceRewardState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getPreviousQuestsPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getProgressPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getProgressPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestsPassed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getTimeToNewQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setChoiceRewardState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setPreviousQuestsPassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setProgressPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setQuestCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setQuestsPassed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setTimeToNewQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/weekly_quests_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_initialize", 
    "getBannerState", 
    "getCards", 
    "getCardsType", 
    "getCurrentRank", 
    "getHasDataError", 
    "getIsQualificationActive", 
    "getRanks", 
    "getRanksType", 
    "getTopPercentage", 
    "getWithIntro", 
    "onGoToRewardsSelection", 
    "onGoToStylePreview", 
    "onGoToVehiclePreview", 
    "onIntroViewed", 
    "setBannerState", 
    "setCards", 
    "setCurrentRank", 
    "setHasDataError", 
    "setIsQualificationActive", 
    "setRanks", 
    "setTopPercentage", 
    "setWithIntro"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getHasDataError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getIsQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getRanksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getWithIntro

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setBannerState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setCurrentRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setHasDataError

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setIsQualificationActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setRanks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setWithIntro

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_rewards_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getSeasonCards", 
    "getSeasonCardsType", 
    "onGoToSeasonStatistics", 
    "setSeasonCards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_statistics_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.getSeasonCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_statistics_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.getSeasonCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_statistics_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.setSeasonCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/gen/view_models/views/lobby/meta_view/pages/yearly_statistics_model.py", 
    "first_line": 30, 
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

- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.getIsDisabled (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.getRewardsCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.setIsDisabled (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel.setRewardsCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ClaimRewardsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getFrom (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getIsLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getLastBestUserPosition (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getOwnSpaID (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalBattlesCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalPosition (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getPersonalScore (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getRecordsCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setFrom (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setIsLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setLastBestUserPosition (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setOwnSpaID (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalBattlesCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalPosition (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setPersonalScore (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setRecordsCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.LeaderboardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.MetaRootViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCurrentDayIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getCustomizationTasksType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getIsLastBestUserPointsValueLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getIsStatisticsLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getLastBestUserPointsValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getPageState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getSeasonStatisticsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getSelectedDayIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsByDay (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsByDayType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getStatisticsUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getTopVehiclesStatistics (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.getTopVehiclesStatisticsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCurrentDayIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setCustomizationTasks (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setIsLastBestUserPointsValueLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setIsStatisticsLoading (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setLastBestUserPointsValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setLeaderboardUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setPageState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setSelectedDayIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsByDay (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsMode (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setStatisticsUpdateTimestamp (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.setTopVehiclesStatistics (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel.seasonStatisticsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ProgressionModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getInitialItemIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.setInitialItemIndex (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.setItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RankRewardsModel — INHERITS → comp7.gui.impl.gen.view_models.views.lobby.meta_view.progression_base_model.ProgressionBaseModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getClaimRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getLeaderboardModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getPageViewId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getProgressionModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getRankRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getScheduleInfoType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getShopModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getSidebarType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getWeeklyQuestsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getYearlyRewardsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.getYearlyStatisticsModelType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.setPageViewId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.claimRewardsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.leaderboardModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.progressionModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.rankRewardsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.scheduleInfo (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.shopModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.sidebar (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.weeklyQuestsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.yearlyRewardsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel.yearlyStatisticsModel (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.RootViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getSeasonType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getTooltipId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.getYearType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.setTooltipId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.season (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — DECLARES_PROPERTY → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel.year (Runtime property descriptor)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ScheduleInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getCurrentRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getIsVehiclesCompareEnabled (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getMaxAchievedRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getProducts (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getProductsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getRankDiscounts (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getRankDiscountsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getSelectedProductId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getShopState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.getVehicleCompareTooltipId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setCurrentRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setIsVehiclesCompareEnabled (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setMaxAchievedRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setProducts (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setRankDiscounts (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setSelectedProductId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setShopState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel.setVehicleCompareTooltipId (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ShopModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.getItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.getItemsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel.setItems (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.SidebarModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addCommand (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getArray (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getBool (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getMap (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getNumber (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getReal (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getResource (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getString (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getView (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._getViewModel (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setArray (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setBool (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setMap (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setNumber (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setReal (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setResource (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setString (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setValue (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setView (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel._setViewModel (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.commit (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.hold (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.rollback (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel.transaction (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getChoiceRewardState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getPreviousQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getProgressPoints (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getProgressPointsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestCardsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.getTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setChoiceRewardState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setPreviousQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setProgressPoints (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setQuestCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setQuestsPassed (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel.setTimeToNewQuests (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.WeeklyQuestsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getBannerState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCardsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getCurrentRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getHasDataError (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getRanks (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getRanksType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.getWithIntro (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setBannerState (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setCurrentRank (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setHasDataError (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setIsQualificationActive (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setRanks (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel.setWithIntro (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyRewardsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel._initialize (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.getSeasonCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.getSeasonCardsType (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel — DECLARES_METHOD → comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel.setSeasonCards (Runtime class dictionary)
- comp7.gui.impl.gen.view_models.views.lobby.meta_view.root_view_model.YearlyStatisticsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:55:24Z | runtime_introspection | Read-only REPL inventory: 220 symbols and 219 relationships.
