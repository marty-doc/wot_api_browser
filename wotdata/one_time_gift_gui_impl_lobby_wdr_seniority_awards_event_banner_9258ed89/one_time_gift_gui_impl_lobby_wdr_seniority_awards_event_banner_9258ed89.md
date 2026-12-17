# one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner runtime API

- Module: one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:15Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IOneTimeGiftController", 
    "Notifiable", 
    "R", 
    "SeniorityAwardsEventBanner", 
    "SimpleNotifier", 
    "WDRSeniorityAwardsBannerTooltip", 
    "WDRSeniorityAwardsEventBanner", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getWDRSeniorityAwardsEventBanner", 
    "pushOTGNotAvailableErrorNotification", 
    "registerSeniorityAwardsBannerClass", 
    "registerWDRSeniorityAwardsEventBanner", 
    "showSeniorityAwards", 
    "time_utils"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branchId", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branchListType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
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
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/skeletons/gui/game_control.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_SeniorityAwardsEventBanner__isBannerSettingSet", 
    "_SeniorityAwardsEventBanner__setBannerSetting", 
    "_eventsService", 
    "_getState", 
    "_hasRewardsToClaim", 
    "_onUpdate", 
    "_seniorityCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft", 
    "_WDRSeniorityAwardsBannerTooltip__oneTimeGiftController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/tooltips/wdr_seniority_awards_banner_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_WDRSeniorityAwardsEventBanner__getTimeToUpdate", 
    "_WDRSeniorityAwardsEventBanner__oneTimeGiftController", 
    "_getState", 
    "_onUpdate", 
    "createToolTipContent", 
    "eventEndDate", 
    "inProgressDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prepare", 
    "timerValue", 
    "update"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable", 
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
  ]
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._WDRSeniorityAwardsEventBanner__getTimeToUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.isBannerAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner"
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.getWDRSeniorityAwardsEventBanner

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.pushOTGNotAvailableErrorNotification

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

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.registerSeniorityAwardsBannerClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.registerWDRSeniorityAwardsEventBanner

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.showSeniorityAwards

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

- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer.events (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificator (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.addNotificators (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.clearNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.startNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable.stopNotification (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SeniorityAwardsEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._WDRSeniorityAwardsBannerTooltip__getBranchTimeLeft (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsBannerTooltip — INHERITS → gui.impl.lobby.user_missions.tooltips.seniority_awards_banner_tooltip.SeniorityAwardsBannerTooltip (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._WDRSeniorityAwardsEventBanner__getTimeToUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._getState (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_METHOD → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.eventEndDate (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner.timerValue (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner.WDRSeniorityAwardsEventBanner — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:15Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 94 relationships.
