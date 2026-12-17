# gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:54Z
- Symbols: 132
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AchievementsEarningViewModel", 
    "AdvancedAchievementEarningLogger", 
    "AdvancedAchievementKeys", 
    "AdvancedAchievementViewKey", 
    "EVENT_BUS_SCOPE", 
    "EarningPopUpView", 
    "EarningPopUpViewMeta", 
    "GLOBAL_FLAG", 
    "IAchievementsController", 
    "IAppLoader", 
    "IViewLifecycleHandler", 
    "R", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewKey", 
    "ViewLifecycleWatcher", 
    "ViewSettings", 
    "_EarningPopUpView", 
    "_NonOverlappingViewsLifecycleHandler", 
    "absolute_import", 
    "createAdvancedAchievementsCatalogInitAchievementIDs", 
    "dependency", 
    "deque", 
    "events", 
    "fillAdvancedAchievementModel", 
    "g_eventBus", 
    "getTutorialGlobalStorage", 
    "partial", 
    "showAdvancedAchievementsCatalogView", 
    "showAdvancedAchievementsView", 
    "showTrophiesView"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getAchievements", 
    "getAchievementsType", 
    "getIsAnimationPlaying", 
    "onGoToAchievement", 
    "onShown", 
    "setAchievements", 
    "setIsAnimationPlaying"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getAchievementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getIsAnimationPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.setAchievements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.setIsAnimationPlaying

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/achievements_earning_view_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "logNotificationClick", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger.logNotificationClick

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger.onViewOpen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/uilogging/advanced_achievement/logger.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACHIEVEMENT_CARD", 
    "ANOTHER_PLAYER", 
    "EARNING_NOTIFICATION", 
    "SUBCATEGORY", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CATALOG", 
    "EARNING", 
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "PLAYER_COLLECTION", 
    "REWARD_SCREEN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EarningPopUpViewMeta.EarningPopUpViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.GLOBAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getAchievementByID

- Kind: method
- Signature: (self, achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getCurrentScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevAchievementsScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevCategoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevPlayerCollectionProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevTrophy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getShowHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTrophiesAchievements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTrophiesAchievementsScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "userId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.initUnseenAdvancedAchievements

- Kind: method
- Signature: (self, achievementsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "achievementsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.seeUnseenAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Kind: method
- Signature: (self, achievementCategory, achievementID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "achievementCategory", 
      "achievementID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevAchievementsScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevCategoryData

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevPlayerCollectionProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevTrophy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setShowHint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "monitoredViewKeys", 
    "onViewAlreadyCreated", 
    "onViewAlreadyLoaded", 
    "onViewCreated", 
    "onViewDestroyed", 
    "onViewLoaded", 
    "onViewLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.monitoredViewKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewAlreadyCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewAlreadyLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewDestroyed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewLoaded

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewLoading

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags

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

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags", 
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

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ViewLifecycleWatcher__onViewCreated", 
    "_ViewLifecycleWatcher__onViewDisposed", 
    "_ViewLifecycleWatcher__onViewLoaded", 
    "_ViewLifecycleWatcher__onViewLoading", 
    "_ViewLifecycleWatcher__subscribeOnViewEvents", 
    "_ViewLifecycleWatcher__unsubscribeFromViewEvents", 
    "monitoredViewKeys", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents

- Kind: method
- Signature: (self, viewKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.monitoredViewKeys

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.start

- Kind: method
- Signature: (self, containerManager, handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "containerManager", 
      "handlers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/view_lifecycle_watcher.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EarningPopUpView__achEarnedEventHandler", 
    "_EarningPopUpView__achievementCloseCallback", 
    "_EarningPopUpView__achievementQueue", 
    "_EarningPopUpView__achievementsController", 
    "_EarningPopUpView__appLoader", 
    "_EarningPopUpView__onGoToAchievement", 
    "_EarningPopUpView__onShown", 
    "_EarningPopUpView__onStopAnimation", 
    "_EarningPopUpView__startAnimation", 
    "_EarningPopUpView__uiLogging", 
    "_EarningPopUpView__viewLifecycleWatcher", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__achEarnedEventHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__achievementCloseCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onGoToAchievement

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onStopAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__startAnimation

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView"
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_NonOverlappingViewsLifecycleHandler__NON_OVERLAPPING_VIEWS", 
    "onViewCreated"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler.onViewCreated

- Kind: method
- Signature: (self, view)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/profile/earning_pop_up_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.createAdvancedAchievementsCatalogInitAchievementIDs

- Kind: function
- Signature: (achievementID, achievementCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "achievementID", 
      "achievementCategory"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.fillAdvancedAchievementModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "achievement", 
      "achievementModel", 
      "withCurrentStage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/achievements/profile_utils.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.getTutorialGlobalStorage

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
    "filename": "scripts/client/gui/shared/tutorial_helper.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.showAdvancedAchievementsCatalogView

- Kind: function
- Signature: (initAchievementIDs, achievementCategory, closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "initAchievementIDs", 
      "achievementCategory", 
      "closeCallback", 
      "parentScreen"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2807, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.showAdvancedAchievementsView

- Kind: function
- Signature: (closeCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "closeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.showTrophiesView

- Kind: function
- Signature: (closeCallback, parentScreen, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "closeCallback", 
      "parentScreen"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2824, 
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

- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getAchievementsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.getIsAnimationPlaying (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.setAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel.setIsAnimationPlaying (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AchievementsEarningViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger.logNotificationClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger.onViewOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementEarningLogger — INHERITS → uilogging.advanced_achievement.logger.AdvancedAchievementMetricsLoger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.AdvancedAchievementViewKey — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpViewMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.EarningPopUpView — INHERITS → gui.Scaleform.daapi.view.meta.EarningPopUpViewMeta.EarningPopUpViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.GLOBAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAchievementsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewAlreadyCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewAlreadyLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.IViewLifecycleHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewDisposed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__onViewLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__subscribeOnViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher._ViewLifecycleWatcher__unsubscribeFromViewEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher.monitoredViewKeys (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewLifecycleWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__achEarnedEventHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__achievementCloseCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onGoToAchievement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__onStopAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._EarningPopUpView__startAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._getListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._EarningPopUpView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler.onViewCreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view._NonOverlappingViewsLifecycleHandler — INHERITS → gui.Scaleform.framework.managers.view_lifecycle_watcher.IViewLifecycleHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.earning_pop_up_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:54Z | runtime_introspection | Read-only REPL inventory: 132 symbols and 129 relationships.
