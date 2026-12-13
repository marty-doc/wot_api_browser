# comp7_light.gui.impl.lobby.user_missions_presenter runtime API

- Module: comp7_light.gui.impl.lobby.user_missions_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:38Z
- Symbols: 102
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.user_missions_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassPresenter", 
    "Comp7LightOverlapCtrlMixin", 
    "Comp7LightUserMissionsPresenter", 
    "EntryPointPresenter", 
    "ProgressionQuestsPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter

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

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Kind: method
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel

- Kind: method
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Kind: method
- Signature: (self, chapterID, widgetState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin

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

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter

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

### comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntryPointPresenter__comp7LightController", 
    "_EntryPointPresenter__comp7LightProgressionController", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenProgression", 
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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ProgressionQuestsPresenter__comp7LightController", 
    "_ProgressionQuestsPresenter__comp7LightProgressionController", 
    "_ProgressionQuestsPresenter__eventsCache", 
    "_ProgressionQuestsPresenter__onMarkAsViewed", 
    "_ProgressionQuestsPresenter__onOpenProgression", 
    "_ProgressionQuestsPresenter__updateBattleQuestData", 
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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter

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

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker, sortKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Kind: method
- Signature: (self, missionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter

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

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Kind: method
- Signature: (self, groups, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Kind: method
- Signature: (self, pluginAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter"
}

### comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter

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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin"
  ]
}

### comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter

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
    "comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.Comp7LightUserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._EntryPointPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.EntryPointPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__onOpenProgression (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._ProgressionQuestsPresenter__updateBattleQuestData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.ProgressionQuestsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.QuestsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.user_missions_presenter.UserMissionsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter — INHERITS → comp7_light.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7LightOverlapCtrlMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.user_missions_presenter._QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:47Z | runtime_introspection | Read-only REPL inventory: 102 symbols and 117 relationships.
