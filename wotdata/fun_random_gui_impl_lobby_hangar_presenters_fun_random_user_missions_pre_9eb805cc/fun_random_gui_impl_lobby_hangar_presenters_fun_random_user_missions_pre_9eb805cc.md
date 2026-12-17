# fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter runtime API

- Module: fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:55Z
- Symbols: 103
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattlePassPresenter", 
    "FunProgressionWatcher", 
    "FunRandomProgressionPresenter", 
    "FunRandomProgressionQuestsPresenter", 
    "FunRandomUserMissionsPresenter", 
    "QuestsPresenter", 
    "R", 
    "UserMissionsPresenter", 
    "_BattlePassPresenter", 
    "_QuestsPresenter", 
    "absolute_import"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillLastSeen

- Kind: method
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillModel

- Kind: method
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillViewModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getTimeLeft

- Kind: method
- Signature: (self, chapterID, widgetState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getWidgetState

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._hasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToShowExtraIntro

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onBattlePassChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._preInitModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._savePresenterLastState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateOptional

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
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
    "setDisabledProgression", 
    "showActiveProgressionPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._rawUpdate

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._updateViewModel

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.setDisabledProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_presenter.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FunRandomProgressionQuestsPresenter__onMarkAsViewed", 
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
    "setDisabledProgression", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._FunRandomProgressionQuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_quests_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_quests_presenter.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_quests_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._rawUpdate

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._updateViewModel

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_quests_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.setDisabledProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_progression_quests_presenter.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CHILDREN", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/hangar/presenters/fun_random_user_missions_presenter.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getModel

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getQuestFromEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onMissionsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._packBonuses

- Kind: method
- Signature: (self, model, data, bonusPacker, sortKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "data", 
      "bonusPacker", 
      "sortKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown

- Kind: method
- Signature: (self, missionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionItem"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/quests_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter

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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup

- Kind: method
- Signature: (self, groups, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged

- Kind: method
- Signature: (self, groupName, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onHidePlugin

- Kind: method
- Signature: (self, pluginAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onShowPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onSlideChanged

- Kind: method
- Signature: (self, selectedSlide)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._removeChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updatePlugins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSelectedSlide

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSlides

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter", 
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

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.slides

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter"
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._BattlePassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
  ]
}

### fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._QuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.BattlePassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — INHERITS → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._FunRandomProgressionQuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — INHERITS → fun_random.gui.impl.lobby.hangar.controllers.fun_random_overlap_controller.FunRandomOverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomProgressionQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.FunRandomUserMissionsPresenter — INHERITS → gui.impl.lobby.hangar.presenters.user_missions_presenter.UserMissionsPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMarkAsViewed (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._QuestsPresenter__onMissionClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._getQuestFromEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._onMissionsChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._packBonuses (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._rawUpdate (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._subscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._unsubscribe (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateCurrentMissionCountDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter._updateViewModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.isVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.onPrbEntitySwitched (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.QuestsPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__onConfigModelUpdated (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._UserMissionsPresenter__removeGroup (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addChildren (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._addPlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getChildComponents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onGroupVisibilityChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onHidePlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onShowPlugin (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._onSlideChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._removeChild (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updatePlugins (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSelectedSlide (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_METHOD → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter._updateSlides (Runtime class dictionary)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.slides (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — DECLARES_PROPERTY → fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter.UserMissionsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter (Runtime class __bases__)
- fun_random.gui.impl.lobby.hangar.presenters.fun_random_user_missions_presenter._QuestsPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.quests_presenter.QuestsPresenter (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:55Z | runtime_introspection | Read-only REPL inventory: 103 symbols and 118 relationships.
