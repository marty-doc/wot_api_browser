# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:01Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassPresenter", 
    "BattleRoayaleQuestsPresenter", 
    "BattleRoyaleBattlePassInProgressTooltipView", 
    "BattleRoyaleEventShopPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "BattleRoyaleProgressionPresenter", 
    "BattleRoyaleUserMissionsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "absolute_import"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen

- Kind: method
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tx", 
      "chapterID", 
      "points", 
      "level", 
      "rewards", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillModel

- Kind: method
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tx", 
      "chapterID", 
      "points", 
      "limit", 
      "level", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft

- Kind: method
- Signature: (self, chapterID, widgetState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "widgetState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isBattlePassExtraChapterSeen", 
      "isBattlePassHolidayChapterSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBattlePassExtraChapterSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._preInitModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewards", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateOptional

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoayaleQuestsPresenter__battleResults", 
    "_BattleRoayaleQuestsPresenter__battleRoyale", 
    "_BattleRoayaleQuestsPresenter__brProgression", 
    "_BattleRoayaleQuestsPresenter__eventsCache", 
    "_BattleRoayaleQuestsPresenter__getAvailability", 
    "_BattleRoayaleQuestsPresenter__getQuests", 
    "_BattleRoayaleQuestsPresenter__getTimeLeft", 
    "_BattleRoayaleQuestsPresenter__handleBattleResultsPosted", 
    "_BattleRoayaleQuestsPresenter__hangarSpace", 
    "_BattleRoayaleQuestsPresenter__initModel", 
    "_BattleRoayaleQuestsPresenter__onMarkAsViewed", 
    "_BattleRoayaleQuestsPresenter__onMissionClick", 
    "_BattleRoayaleQuestsPresenter__onProgressSettingsChanged", 
    "_BattleRoayaleQuestsPresenter__onSpaceCreate", 
    "_BattleRoayaleQuestsPresenter__onSyncCompleted", 
    "_BattleRoayaleQuestsPresenter__onVehicleLoaded", 
    "_BattleRoayaleQuestsPresenter__refresh", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_getQuestFromEvent", 
    "_onLoading", 
    "_rawUpdate", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "prepare", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted

- Kind: method
- Signature: (self, reusableInfo, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reusableInfo", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getModel

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleRoyaleBattlePassInProgressTooltipView__battleRoyaleController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon"
  ], 
  "bases": [
    "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleEventShopPresenter__battleRoyaleController", 
    "_BattleRoyaleEventShopPresenter__itemsCache", 
    "_BattleRoyaleEventShopPresenter__onOpenShop", 
    "_BattleRoyaleEventShopPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/event_shop_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleProgressionPresenter__brProgression", 
    "_BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted", 
    "_BattleRoyaleProgressionPresenter__onShowProgressionClick", 
    "_BattleRoyaleProgressionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/progression_presenter.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BATTLE_ROYALE_WIDGET_ALIAS", 
    "_CHILDREN", 
    "_WIDGET_ALIAS", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addChild"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/user_missions_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Kind: method
- Signature: (self, groups, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groups", 
      "groupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "groupName", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Kind: method
- Signature: (self, pluginAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSlide"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._removeChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/user_missions_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.slides

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter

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
    "_createInProgressTooltipView"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/user_missions/hangar_widget/presenters/user_missions_presenter.py", 
    "first_line": 22, 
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

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getAvailability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__getTimeLeft (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__handleBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__initModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onMissionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onProgressSettingsChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSpaceCreate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onSyncCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__onVehicleLoaded (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._BattleRoayaleQuestsPresenter__refresh (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter._rawUpdate (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.hasDeferModelUpdate (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoayaleQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleBattlePassInProgressTooltipView — INHERITS → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onProgressionAnimationCompleted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__onShowProgressionClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._BattleRoyaleProgressionPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleProgressionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.BattleRoyaleUserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter.UserMissionsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.user_missions_presenter._BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:01Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 114 relationships.
