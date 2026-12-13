# comp7.gui.impl.lobby.user_missions_presenter runtime API

- Module: comp7.gui.impl.lobby.user_missions_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:10Z
- Symbols: 133
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.user_missions_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattlePassPresenter", 
    "COMP7_HANGAR_ALIASES", 
    "Comp7OverlapCtrlMixin", 
    "Comp7UserMissionsPresenter", 
    "EntryPointPresenter", 
    "EventBannersPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "WeeklyQuestsWidgetPresenter", 
    "_BattlePassPresenter", 
    "_EventBannersPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "GROUP", 
    "_BattlePassPresenter__battlePass", 
    "_BattlePassPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createInProgressTooltipView", 
    "_delayedUpdateAfterSpaceCreated", 
    "_fillLastSeen", 
    "_fillModel", 
    "_fillViewModel", 
    "_finalize", 
    "_getAppearAnimationState", 
    "_getEvents", 
    "_getTimeLeft", 
    "_getUncompletedExtraChapterID", 
    "_getWidgetState", 
    "_hasExtraChapter", 
    "_isIntroAnimationPlayed", 
    "_needToRemindExtraChapter", 
    "_needToShowExtraIntro", 
    "_onBattlePassChanged", 
    "_onClick", 
    "_onIntroAnimationPlayed", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_onSpaceCreate", 
    "_onWidgetUnmounted", 
    "_preInitModel", 
    "_rawUpdate", 
    "_savePresenterLastState", 
    "_updateData", 
    "_updateOptional", 
    "_updateViewModel", 
    "battlePassService", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Kind: method
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel

- Kind: method
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Kind: method
- Signature: (self, chapterID, widgetState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin"
}

### comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EntryPointPresenter__comp7Controller", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenMetaClick", 
    "_EntryPointPresenter__updateProgressionData", 
    "_EntryPointPresenter__updateQualificationData", 
    "_EntryPointPresenter__updateRating", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "getPrevUmgProgressionPointsSeen", 
    "setUmgProgressionPointsSeen", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateRating

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.setUmgProgressionPointsSeen

- Kind: method
- Signature: (curPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "GROUP", 
    "_EventBannersPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_allBannersOnDisappear", 
    "_delayedUpdateAfterSpaceCreated", 
    "_eventsService", 
    "_fillBannerModel", 
    "_finalize", 
    "_getEventEntries", 
    "_getEvents", 
    "_onAppearAnimationPlayed", 
    "_onBannerUpdate", 
    "_onEventClicked", 
    "_onEventsUpdated", 
    "_onLoading", 
    "_onSpaceCreate", 
    "_pickPendingAnimationIfExist", 
    "_rawUpdate", 
    "_updateBanner", 
    "createToolTipContent", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._fillBannerModel

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEventEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onBannerUpdate

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventClicked

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist

- Kind: method
- Signature: (self, bannerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._updateBanner

- Kind: method
- Signature: (self, banner)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "GROUP", 
    "_QuestsPresenter__onMarkAsViewed", 
    "_QuestsPresenter__onMissionClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onChanged", 
    "_onLoading", 
    "_onMissionsChanged", 
    "_packBonuses", 
    "_rawUpdate", 
    "_subscribe", 
    "_unsubscribe", 
    "_updateCurrentMissionCountDown", 
    "_updateViewModel", 
    "createToolTipContent", 
    "eventsCache", 
    "isVisible", 
    "missionsService", 
    "onPrbEntitySwitched", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker, sortKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Kind: method
- Signature: (self, missionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_CHILDREN", 
    "_DEFAULT_SLIDE_ID", 
    "_UserMissionsPresenter__onConfigModelUpdated", 
    "_UserMissionsPresenter__removeGroup", 
    "_WIDGET_ALIAS", 
    "_WIDGET_SLIDER_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild", 
    "_addChildren", 
    "_addPlugin", 
    "_getChildComponents", 
    "_getEvents", 
    "_missionsContainerService", 
    "_onGroupVisibilityChanged", 
    "_onHidePlugin", 
    "_onLoading", 
    "_onShowPlugin", 
    "_onSlideChanged", 
    "_removeChild", 
    "_updatePlugins", 
    "_updateSelectedSlide", 
    "_updateSlides", 
    "_widgetService", 
    "slides", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Kind: method
- Signature: (self, groups, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Kind: method
- Signature: (self, pluginAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_WeeklyQuestsWidgetPresenter__comp7WeeklyQuestsCtrl", 
    "_WeeklyQuestsWidgetPresenter__eventsCache", 
    "_WeeklyQuestsWidgetPresenter__getQuestsState", 
    "_WeeklyQuestsWidgetPresenter__onGoToRewardsSelection", 
    "_WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests", 
    "_WeeklyQuestsWidgetPresenter__onMarkAsViewed", 
    "_WeeklyQuestsWidgetPresenter__onPollServerTime", 
    "_WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated", 
    "_WeeklyQuestsWidgetPresenter__setPrevQuestData", 
    "_WeeklyQuestsWidgetPresenter__updateQuestData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData

- Kind: method
- Signature: (self, quest, questNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EventBannersPresenter__ALLOWED_EVENT_IDS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEventEntries"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

### comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter._getEventEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter"
}

### comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7OverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.Comp7UserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__updateRating (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.setUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._allBannersOnDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._fillBannerModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEventEntries (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onAppearAnimationPlayed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onBannerUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventClicked (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onEventsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._onSpaceCreate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._pickPendingAnimationIfExist (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter._updateBanner (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.EventBannersPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__getQuestsState (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToRewardsSelection (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onGoToWeeklyQuests (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onPollServerTime (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__onWeeklyQuestsUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__setPrevQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._WeeklyQuestsWidgetPresenter__updateQuestData (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter.WeeklyQuestsWidgetPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter._getEventEntries (Runtime class dictionary)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._EventBannersPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.event_banners_presenter.EventBannersPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.user_missions_presenter._QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:10Z | runtime_introspection | Read-only REPL inventory: 133 symbols and 152 relationships.
