# fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view runtime API

- Module: fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:00Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ChatSubview", 
    "FunAssetPacksMixin", 
    "FunRandomMembersView", 
    "FunSubModesWatcher", 
    "PrebattleTypes", 
    "R", 
    "SquadMembersView", 
    "absolute_import", 
    "backport", 
    "getPlatoonBonusState", 
    "hasDesiredSubMode"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelController"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isHistoryMessage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelCtrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FunRandomMembersView__onSubModeSelected", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_getTitle", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_removeListeners", 
    "_setHeaderBg", 
    "_updateFindPlayersButton"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._FunRandomMembersView__onSubModeSelected

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._getTitle

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fileName", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/platoon/view/fun_platoon_members_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "subModesIDs", 
      "isOrdered"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subModesIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "subModesWatcher", 
      "subModeID"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "subModesWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "method"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "method", 
      "desiredOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "desiredOnly", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLEROYAL", 
    "COMP7", 
    "COMP7LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUNRANDOM", 
    "MAPBOX", 
    "SQUAD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "isSpeak"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFocusIn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWindowOpened"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subview"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotLabelArray", 
      "slotLabelHtml"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fileName", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "accID", 
      "isWTREnabled", 
      "slotData", 
      "playerData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView"
}

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.getPlatoonBonusState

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

### fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.hasDesiredSubMode

- Kind: function
- Signature: (defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 66, 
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

- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — DECLARES_PROPERTY → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._FunRandomMembersView__onSubModeSelected (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._addSubviews (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._getTitle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._onFindPlayers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._setHeaderBg (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView._updateFindPlayersButton (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunRandomMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_METHOD → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — DECLARES_PROPERTY → fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- fun_random.gui.impl.lobby.platoon.view.fun_platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:00Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 119 relationships.
