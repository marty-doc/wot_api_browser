# story_mode.gui.shared.utils runtime API

- Module: story_mode.gui.shared.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:41Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### story_mode.gui.shared.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AsyncEvent", 
    "AwardsPacker", 
    "EntityState", 
    "IAppLoader", 
    "POP_UP_CRITERIA", 
    "RewardModel", 
    "StoryModeBonusesAwardsComposer", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "dependency", 
    "formatAndFillRewards", 
    "getImgPath", 
    "getRewardList", 
    "getSMFormattersMap", 
    "getTasksCount", 
    "missionsSchema", 
    "typing", 
    "viewitems", 
    "waitForLobby", 
    "wg_async", 
    "wg_await"
  ]
}

### story_mode.gui.shared.utils.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.shared.utils.AsyncEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_cancel", 
    "clear", 
    "destroy", 
    "is_set", 
    "set", 
    "wait"
  ], 
  "bases": [
    "wg_async.AsyncObject"
  ]
}

### story_mode.gui.shared.utils.AsyncEvent._cancel

- Kind: method
- Signature: (self, promise)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AsyncEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AsyncEvent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AsyncEvent.is_set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AsyncEvent.set

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AsyncEvent.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AsyncEvent"
}

### story_mode.gui.shared.utils.AwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.shared.utils.AwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

### story_mode.gui.shared.utils.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

### story_mode.gui.shared.utils.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.AwardsPacker"
}

### story_mode.gui.shared.utils.EntityState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREATED", 
    "CREATING", 
    "DISPOSED", 
    "DISPOSING", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.shared.utils.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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

### story_mode.gui.shared.utils.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.IAppLoader"
}

### story_mode.gui.shared.utils.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode.gui.shared.utils.RewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getIconType", 
    "getName", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "icon", 
    "setName", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.shared.utils.RewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.getIconType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.RewardModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.RewardModel"
}

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_bonusesSortFunction", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._bonusesSortFunction

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

### story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer"
}

### story_mode.gui.shared.utils.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode.gui.shared.utils.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### story_mode.gui.shared.utils.formatAndFillRewards

- Kind: function
- Signature: (rewards, rewardsModel, idGenerator, bonusCache, maxBonusesInView)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.getImgPath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.getRewardList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.getSMFormattersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.getTasksCount

- Kind: function
- Signature: (progressInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.waitForLobby

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode.gui.shared.utils.wg_await

- Kind: function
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

- story_mode.gui.shared.utils.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent._cancel (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent.clear (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent.destroy (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent.is_set (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent.set (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — DECLARES_METHOD → story_mode.gui.shared.utils.AsyncEvent.wait (Runtime class dictionary)
- story_mode.gui.shared.utils.AsyncEvent — INHERITS → wg_async.AsyncObject (Runtime class __bases__)
- story_mode.gui.shared.utils.AwardsPacker — DECLARES_METHOD → story_mode.gui.shared.utils.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- story_mode.gui.shared.utils.AwardsPacker — DECLARES_METHOD → story_mode.gui.shared.utils.AwardsPacker.format (Runtime class dictionary)
- story_mode.gui.shared.utils.AwardsPacker — DECLARES_METHOD → story_mode.gui.shared.utils.AwardsPacker.getFormatters (Runtime class dictionary)
- story_mode.gui.shared.utils.AwardsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.EntityState — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — DECLARES_METHOD → story_mode.gui.shared.utils.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.shared.utils.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel._initialize (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.getIconType (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.getName (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.getTooltipContentId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.getTooltipId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.getValue (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.setName (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.setTooltipContentId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.setTooltipId (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_METHOD → story_mode.gui.shared.utils.RewardModel.setValue (Runtime class dictionary)
- story_mode.gui.shared.utils.RewardModel — DECLARES_PROPERTY → story_mode.gui.shared.utils.RewardModel.icon (Runtime property descriptor)
- story_mode.gui.shared.utils.RewardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer — DECLARES_METHOD → story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._bonusesSortFunction (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer — DECLARES_METHOD → story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonus (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer — DECLARES_METHOD → story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packBonuses (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer — DECLARES_METHOD → story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer._packMergedBonuses (Runtime class dictionary)
- story_mode.gui.shared.utils.StoryModeBonusesAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- story_mode.gui.shared.utils.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode.gui.shared.utils.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.shared.utils.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.shared.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- story_mode.gui.shared.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:41Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 56 relationships.
