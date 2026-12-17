# gui.impl.lobby.platoon.view.platoon_members_view runtime API

- Module: gui.impl.lobby.platoon.view.platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:58Z
- Symbols: 514
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.view.platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "AlertTooltip", 
    "BackportContextMenuWindow", 
    "Badge", 
    "BattleRoyaleMembersView", 
    "BigWorld", 
    "BonusCapsConst", 
    "BonusModel", 
    "BonusState", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CTRL_ENTITY_TYPE", 
    "CallbackDelayer", 
    "ChannelCarouselEvent", 
    "ChatSubview", 
    "Configs", 
    "EVENT_BUS_SCOPE", 
    "Enum", 
    "EpicMembersView", 
    "EventMembersView", 
    "IBattleRoyaleController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES", 
    "MapboxMembersView", 
    "MembersWindow", 
    "MembersWindowModel", 
    "PLAYER_GUI_STATUS", 
    "PREBATTLE_ALIASES", 
    "PROTO_TYPE", 
    "PrebattleTypes", 
    "PreloadableWindow", 
    "PremiumConfigs", 
    "R", 
    "REQUEST_TYPE", 
    "SFViewLoadParams", 
    "SettingsPopover", 
    "SlotLabelElementModel", 
    "SlotLabelHtmlParser", 
    "SlotModel", 
    "SquadActionButtonStateVO", 
    "SquadBonusTooltipContent", 
    "SquadMembersView", 
    "TiersLimitSubview", 
    "Types", 
    "UNDEFINED_ESTIMATED_TIME", 
    "USER_TAG", 
    "VOIP", 
    "ViewImpl", 
    "ViewSettings", 
    "WTRTooltip", 
    "WindowFlags", 
    "WindowStatus", 
    "_LayoutStyle", 
    "_MULTIPLE_FREE_SLOTS_BORDER", 
    "_floatToPercents", 
    "_logger", 
    "_strButtons", 
    "adisp_process", 
    "backport", 
    "channel_num_gen", 
    "createContextMenuData", 
    "dependency", 
    "events", 
    "fillPrestigeEmblemModel", 
    "fillVehicleModel", 
    "formatSearchEstimatedTime", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getMemberContextMenuData", 
    "getPlatoonBonusState", 
    "hasVehiclePrestige", 
    "i18n", 
    "logging", 
    "prb_getters", 
    "proto_getter"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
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

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/tooltip/platoon_alert_tooltip.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip"
}

### gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_Badge__checkLayout", 
    "_Badge__checkType", 
    "_Badge__getIconPath", 
    "_compare", 
    "achievedAt", 
    "badgeID", 
    "data", 
    "getAwardBadgeIcon", 
    "getBadgeClass", 
    "getBadgeIDFromIconPath", 
    "getBadgeVO", 
    "getBigIcon", 
    "getBigIconById", 
    "getDynamicContent", 
    "getHighlightIcon", 
    "getHugeIcon", 
    "getIconPostfix", 
    "getIconX110", 
    "getIconX320", 
    "getLongUserDescription", 
    "getName", 
    "getShortUserName", 
    "getSmallIcon", 
    "getSmallIconById", 
    "getSuffixSmallIcon", 
    "getSuffixSmallIconByID", 
    "getThumbnailIcon", 
    "getUserDescription", 
    "getUserName", 
    "getWeight", 
    "group", 
    "hasDynamicContent", 
    "isAchievable", 
    "isAchieved", 
    "isCollapsible", 
    "isNew", 
    "isObsolete", 
    "isPrefixLayout", 
    "isSelected", 
    "isSuffixLayout", 
    "isTemporary", 
    "isVisibleAsAchievable", 
    "showCongratsView"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkLayout

- Kind: method
- Signature: (self, badgeLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeLayout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkType

- Kind: method
- Signature: (self, badgeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "badgeType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__getIconPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "size", 
      "shortIconName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getAwardBadgeIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeIDFromIconPath

- Kind: method
- Signature: (iconPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "size", 
      "extraData", 
      "shortIconName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIconById

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getDynamicContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHighlightIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconPostfix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX110

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX320

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getLongUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getShortUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIconById

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIconByID

- Kind: method
- Signature: (cls, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "badgeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getThumbnailIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.hasDynamicContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isCollapsible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isObsolete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isPrefixLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isSuffixLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.Badge.isVisibleAsAchievable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Badge", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/badge.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleRoyaleMembersView__battleRoyaleController", 
    "_BattleRoyaleMembersView__sortCurrentUser", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getIsVehiclePremium", 
    "_getPlatoonSlotsData", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_setHeaderBg"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser

- Kind: method
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView", 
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
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusCapsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "FREE_XP", 
    "GOLD", 
    "XP", 
    "_initialize", 
    "getAmount", 
    "getCurrency", 
    "setAmount", 
    "setCurrency"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/bonus_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/bonus_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/bonus_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.BonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/bonus_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.BonusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ChannelCarouselEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_ALL_EXCEPT_CURRENT", 
    "CLOSE_BUTTON_CLICK", 
    "MINIMIZE_ALL_CHANNELS", 
    "ON_WINDOW_CHANGE_FOCUS", 
    "ON_WINDOW_CHANGE_OPEN_STATE", 
    "OPEN_BUTTON_CLICK"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview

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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview"
}

### gui.impl.lobby.platoon.view.platoon_members_view.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.platoon.view.platoon_members_view.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_prebattleType", 
    "_setNoBonusInformation"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_setNoBonusInformation"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANNEL_CAROUSEL_ITEM_TYPE_MESSENGER", 
    "CHANNEL_CAROUSEL_ITEM_TYPE_PREBATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSubviews", 
    "_onFindPlayers", 
    "_prebattleType", 
    "_updateFindPlayersButton"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_MembersWindow__platoonCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_initialize", 
    "btnFindPlayers", 
    "btnInviteFriends", 
    "btnSwitchReady", 
    "getBtnFindPlayersType", 
    "getBtnInviteFriendsType", 
    "getBtnSwitchReadyType", 
    "getFooterMessage", 
    "getHeaderType", 
    "getIsCommander", 
    "getIsFooterMessageGrey", 
    "getIsHorizontal", 
    "getIsShort", 
    "getPrebattleType", 
    "getShouldShowFindPlayersButton", 
    "getSlots", 
    "getSlotsType", 
    "getWindowTooltipBody", 
    "getWindowTooltipHeader", 
    "header", 
    "onFocusChange", 
    "setFooterMessage", 
    "setIsCommander", 
    "setIsFooterMessageGrey", 
    "setIsHorizontal", 
    "setIsShort", 
    "setPrebattleType", 
    "setShouldShowFindPlayersButton", 
    "setSlots", 
    "setWindowTooltipBody", 
    "setWindowTooltipHeader"
  ], 
  "bases": [
    "gui.impl.gen.view_models.windows.window_model.WindowModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnFindPlayers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnInviteFriends

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnSwitchReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnFindPlayersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnInviteFriendsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnSwitchReadyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getFooterMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getHeaderType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsFooterMessageGrey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsHorizontal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsShort

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getShouldShowFindPlayersButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.header

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setFooterMessage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsCommander

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsFooterMessageGrey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsHorizontal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsShort

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setPrebattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setShouldShowFindPlayersButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/members_window_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.PLAYER_GUI_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE", 
    "CREATOR", 
    "LOCKED", 
    "NORMAL", 
    "READY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes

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

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isPreloading", 
    "_onContentReady", 
    "preload"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._isPreloading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow.preload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover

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
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getContent", 
    "getStyleJson", 
    "getType", 
    "setContent", 
    "setStyleJson", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getStyleJson

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setContent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setStyleJson

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_label_element_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SlotLabelHtmlParser__attrsToDict", 
    "getElements", 
    "handle_data", 
    "handle_starttag"
  ], 
  "bases": [
    "HTMLParser.HTMLParser", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser._SlotLabelHtmlParser__attrsToDict

- Kind: method
- Signature: (attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/slot_label_html_handler.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.getElements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/slot_label_html_handler.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/slot_label_html_handler.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/slot_label_html_handler.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getErrorType", 
    "getEstimatedTime", 
    "getInfoText", 
    "getIsDisabled", 
    "getIsEmpty", 
    "getIsInBattle", 
    "getIsSearching", 
    "getPlayerType", 
    "getPrebattleType", 
    "getSearchStartTime", 
    "getSlotId", 
    "getSlotLabelElements", 
    "getSlotLabelElementsType", 
    "player", 
    "setErrorType", 
    "setEstimatedTime", 
    "setInfoText", 
    "setIsDisabled", 
    "setIsEmpty", 
    "setIsInBattle", 
    "setIsSearching", 
    "setPrebattleType", 
    "setSearchStartTime", 
    "setSlotId", 
    "setSlotLabelElements"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getErrorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getInfoText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsSearching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPlayerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSearchStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setErrorType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setEstimatedTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setInfoText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsEmpty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsInBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsSearching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setPrebattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSearchStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotLabelElements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getArenaStateStr", 
    "_getIdleStateStr", 
    "_getLabel", 
    "_getReadyValidInSlotStateStr", 
    "_isEnabled"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._isEnabled

- Kind: method
- Signature: (self, isValid, restriction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isValid", 
      "restriction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SquadBonusTooltipContent__eventsCache", 
    "_SquadBonusTooltipContent__hangarGuiCtrl", 
    "_SquadBonusTooltipContent__lobbyContext", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleType", 
      "bonusState"
    ], 
    "code_flags": 79, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/premacc/squad_bonus_tooltip_content.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView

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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView"
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_TiersLimitSubview__addListeners", 
    "_TiersLimitSubview__lobbyContext", 
    "_TiersLimitSubview__onMembersUpdate", 
    "_TiersLimitSubview__onReset", 
    "_TiersLimitSubview__onServerSettingsChange", 
    "_TiersLimitSubview__onSettingsChanged", 
    "_TiersLimitSubview__onShow", 
    "_TiersLimitSubview__platoonCtrl", 
    "_TiersLimitSubview__removeListeners", 
    "_TiersLimitSubview__settingsCore", 
    "_TiersLimitSubview__updateSettingsButtonIsPressedState", 
    "_TiersLimitSubview__updateTierFilterString", 
    "_TiersLimitSubview__updateViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createToolTipContent", 
    "hideSettings", 
    "resetState", 
    "setShowCallback", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.resetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.setShowCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_limit_subview.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview"
}

### gui.impl.lobby.platoon.view.platoon_members_view.Types

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IMAGE", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.UNDEFINED_ESTIMATED_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl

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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings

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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings", 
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

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings"
}

### gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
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

### gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/tooltip/platoon_wtr_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip"
}

### gui.impl.lobby.platoon.view.platoon_members_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HORIZONTAL", 
    "HORIZONTAL_SHORT", 
    "VERTICAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view._MULTIPLE_FREE_SLOTS_BORDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.platoon.view.platoon_members_view._floatToPercents

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.platoon.view.platoon_members_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "level", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prestige/prestige_helpers.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.formatSearchEstimatedTime

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.platoon.view.platoon_members_view.getMemberContextMenuData

- Kind: function
- Signature: (event, platoonSlotsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "platoonSlotsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.platoon.view.platoon_members_view.getPlatoonBonusState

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

### gui.impl.lobby.platoon.view.platoon_members_view.hasVehiclePrestige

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

### gui.impl.lobby.platoon.view.platoon_members_view.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.impl.lobby.platoon.view.platoon_members_view.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.view.platoon_members_view.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.AlertTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__checkType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge._Badge__getIconPath (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge._compare (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getAwardBadgeIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeClass (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeIDFromIconPath (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBadgeVO (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getBigIconById (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getDynamicContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHighlightIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getHugeIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconPostfix (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX110 (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getIconX320 (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getLongUserDescription (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getShortUserName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSmallIconById (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getSuffixSmallIconByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getThumbnailIcon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserDescription (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getUserName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.getWeight (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.hasDynamicContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isCollapsible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isNew (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isObsolete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isPrefixLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isSuffixLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Badge.isVisibleAsAchievable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Badge — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BattleRoyaleMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusCapsConst — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getAmount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.getCurrency (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setAmount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.BonusModel.setCurrency (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.BonusState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.destroy (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Enum — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EpicMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.EventMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MESSENGER_CHANNEL_CAROUSEL_ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MapboxMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnFindPlayersType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnInviteFriendsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getBtnSwitchReadyType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getFooterMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getHeaderType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsFooterMessageGrey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsHorizontal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getIsShort (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getShouldShowFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.getWindowTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setFooterMessage (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsFooterMessageGrey (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsHorizontal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setIsShort (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setShouldShowFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.setWindowTooltipHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnFindPlayers (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnInviteFriends (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.btnSwitchReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel.header (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindowModel — INHERITS → gui.impl.gen.view_models.windows.window_model.WindowModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.MembersWindow — INHERITS → gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PLAYER_GUI_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.PreloadableWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.REQUEST_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SettingsPopover — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getStyleJson (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.getType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setStyleJson (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel.setType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelElementModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser._SlotLabelHtmlParser__attrsToDict (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.getElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_data (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser.handle_starttag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — INHERITS → HTMLParser.HTMLParser (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotLabelHtmlParser — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SlotModel.player (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getLabel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO._isEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadActionButtonStateVO — INHERITS → gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadBonusTooltipContent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onMembersUpdate (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onReset (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__onShow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateSettingsButtonIsPressedState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateTierFilterString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._TiersLimitSubview__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.setShowCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.TiersLimitSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.Types — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip — DECLARES_PROPERTY → gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.platoon_members_view.WTRTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view._LayoutStyle — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view.proto_getter — DECLARES_METHOD → gui.impl.lobby.platoon.view.platoon_members_view.proto_getter.get (Runtime class dictionary)
- gui.impl.lobby.platoon.view.platoon_members_view.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.impl.lobby.platoon.view.platoon_members_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_members_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → VOIP (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.platoon_members_view — IMPORTS → messenger.ext.channel_num_gen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:58Z | runtime_introspection | Read-only REPL inventory: 514 symbols and 517 relationships.
