# holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip runtime API

- Module: holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:37Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "HoChallengeTokenTooltipModel", 
    "ICelebritySceneController", 
    "NyChallengeTokenTooltip", 
    "R", 
    "TokenType", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getMissionsAmount", 
    "getTokenType", 
    "setMissionsAmount", 
    "setTokenType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.getMissionsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.getTokenType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.setMissionsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.setTokenType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/tooltips/ho_challenge_token_tooltip_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NyChallengeTokenTooltip__celebritySceneController", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip._onLoading

- Kind: method
- Signature: (self, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ho_challenge_token_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.TokenType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "MASTERY", 
    "SIMPLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl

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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings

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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings", 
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

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings"
}

### holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.getMissionsAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.getTokenType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.setMissionsAmount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel.setTokenType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.HoChallengeTokenTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.NyChallengeTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.TokenType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ho_challenge_token_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:37Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 49 relationships.
