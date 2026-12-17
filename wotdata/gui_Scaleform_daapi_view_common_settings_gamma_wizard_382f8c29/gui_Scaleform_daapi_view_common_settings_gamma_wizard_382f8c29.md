# gui.Scaleform.daapi.view.common.settings.gamma_wizard runtime API

- Module: gui.Scaleform.daapi.view.common.settings.gamma_wizard
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:42Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.settings.gamma_wizard

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GameEvent", 
    "GammaWizardView", 
    "GammaWizardViewMeta", 
    "LayerVisibilityMixin", 
    "SETTINGS", 
    "absolute_import", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GameEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_VALUE", 
    "MAX_VALUE", 
    "MIN_VALUE", 
    "_GammaWizardView__onExternalBackgroundAlphaChange", 
    "_dispose", 
    "_populate", 
    "onApply", 
    "onChangeGamma", 
    "onClose", 
    "onReset", 
    "updateTexture"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin", 
    "gui.Scaleform.daapi.view.meta.GammaWizardViewMeta.GammaWizardViewMeta"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._GammaWizardView__onExternalBackgroundAlphaChange

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onApply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onChangeGamma

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.updateTexture

- Kind: method
- Signature: (self, x, y, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/gamma_wizard.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_initDataS", 
    "onApply", 
    "onChangeGamma", 
    "onClose", 
    "onReset", 
    "updateTexture"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.as_initDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onApply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onChangeGamma

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.updateTexture

- Kind: method
- Signature: (self, x, y, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/GammaWizardViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/mixins.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/mixins.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 816, 
  "attribute_names": [
    "AIM_ARMORFLASHLIGHT_COLORSCHEMAS", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_GREENSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDSHADES_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_LABEL", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_COLORSCHEMA_REDYELLOWGREEN_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_ENABLED_LABEL", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_BODY", 
    "AIM_ARMORFLASHLIGHT_ENABLED_TOOLTIP_HEADER", 
    "AIM_ARMORFLASHLIGHT_FILL_LABEL", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN1", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN2", 
    "AIM_ARMORFLASHLIGHT_FILL_PATTERN3", 
    "AIM_ARMORFLASHLIGHT_OPACITY", 
    "AIM_ARMORFLASHLIGHT_PERFORMANCEIMPACT", 
    "AIM_ARMORFLASHLIGHT_RESOLUTIONSCALING", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_HIGH", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_LOW", 
    "AIM_ARMORFLASHLIGHT_RESOLUTION_MEDIUM", 
    "AIM_CASSETTE", 
    "AIM_CENTRALTAG", 
    "AIM_CENTRALTAG_TYPE0", 
    "AIM_CENTRALTAG_TYPE1", 
    "AIM_CENTRALTAG_TYPE10", 
    "AIM_CENTRALTAG_TYPE11", 
    "AIM_CENTRALTAG_TYPE12", 
    "AIM_CENTRALTAG_TYPE13", 
    "AIM_CENTRALTAG_TYPE2", 
    "AIM_CENTRALTAG_TYPE3", 
    "AIM_CENTRALTAG_TYPE4", 
    "AIM_CENTRALTAG_TYPE5", 
    "AIM_CENTRALTAG_TYPE6", 
    "AIM_CENTRALTAG_TYPE7", 
    "AIM_CENTRALTAG_TYPE8", 
    "AIM_CENTRALTAG_TYPE9", 
    "AIM_CONDITION", 
    "AIM_GUNTAG", 
    "AIM_GUNTAG_TYPE0", 
    "AIM_GUNTAG_TYPE1", 
    "AIM_GUNTAG_TYPE10", 
    "AIM_GUNTAG_TYPE11", 
    "AIM_GUNTAG_TYPE12", 
    "AIM_GUNTAG_TYPE13", 
    "AIM_GUNTAG_TYPE14", 
    "AIM_GUNTAG_TYPE2", 
    "AIM_GUNTAG_TYPE3", 
    "AIM_GUNTAG_TYPE4", 
    "AIM_GUNTAG_TYPE5", 
    "AIM_GUNTAG_TYPE6", 
    "AIM_GUNTAG_TYPE7", 
    "AIM_GUNTAG_TYPE8", 
    "AIM_GUNTAG_TYPE9", 
    "AIM_MIXING", 
    "AIM_MIXING_TYPE0", 
    "AIM_MIXING_TYPE1", 
    "AIM_MIXING_TYPE2", 
    "AIM_MIXING_TYPE3", 
    "AIM_MIXING_TYPE4", 
    "AIM_MIXING_TYPE5", 
    "AIM_MIXING_TYPE6", 
    "AIM_NET", 
    "AIM_NET_TYPE0", 
    "AIM_NET_TYPE1", 
    "AIM_NET_TYPE2", 
    "AIM_NET_TYPE3", 
    "AIM_RELOADER", 
    "AIM_RELOADERTIMER", 
    "AIM_SPG_AIMENTRANCEMODE", 
    "AIM_SPG_AIMENTRANCEMODE_LAST", 
    "AIM_SPG_AIMENTRANCEMODE_STRATEGIC", 
    "AIM_SPG_AIMENTRANCEMODE_TRAJECTORY", 
    "AIM_SPG_AUTOCHANGEAIMMODE", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_BODY", 
    "AIM_SPG_AUTOCHANGEAIMMODE_TOOLTIP_HEADER", 
    "AIM_SPG_SCROLLSMOOTHINGENABLED", 
    "AIM_SPG_SHOTSRESULTINDICATOR", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_BODY", 
    "AIM_SPG_SHOTSRESULTINDICATOR_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSCALEWIDGET", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_BODY", 
    "AIM_SPG_SPGSCALEWIDGET_TOOLTIP_HEADER", 
    "AIM_SPG_SPGSTRATEGICCAMMODE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_ALT", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_BASE", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_BODY", 
    "AIM_SPG_SPGSTRATEGICCAMMODE_TOOLTIP_HEADER", 
    "AIM_X2", 
    "AIM_ZOOMINDICATOR", 
    "ALTERNATIVEVOICES_LABELS", 
    "ALTERNATIVEVOICES_LABELS_VOICEBATTLE", 
    "APPLY_BUTTON", 
    "AUTODETECTBUTTON", 
    "AUTODETECTBUTTON_DESCRIPTION", 
    "BATTLECOMM_ENABLECOMMENDATIONS", 
    "BATTLECOMM_SHOWCALLOUTMESSAGES", 
    "BATTLECOMM_SHOWCOMMINPLAYERLIST", 
    "BATTLECOMM_SHOWLOCATIONMARKERS", 
    "BATTLECOMM_SHOWMARKERS", 
    "BATTLECOMM_SHOWSTICKYMARKERS", 
    "BORDERLESSSIZE", 
    "BORDERLESSSIZE_DESCRIPTION", 
    "CANCEL_BUTTON", 
    "CHAT_CENSORSHIPMESSAGES", 
    "CHAT_CHATCONTACTSLISTONLY", 
    "CHAT_DISABLEBATTLECHAT", 
    "CHAT_ENABLESTORECHANNELSWINDOWS", 
    "CHAT_ENABLESTOREMANAGEMENTWINDOWS", 
    "CHAT_INVITESFROMFRIENDSONLY", 
    "CHAT_RECEIVECLANINVITESNOTIFICATIONS", 
    "CHAT_RECEIVEFRIENDSHIPREQUEST", 
    "CHAT_RECEIVEINVITESINBATTLE", 
    "CHAT_REMOVESPAM", 
    "CHAT_SHOWDATEMESSAGE", 
    "CHAT_SHOWJOINLEAVEMESSAGES", 
    "CHAT_SHOWTIMEMESSAGE", 
    "COLORCORRECTION", 
    "COLORCORRECTIONBTN_LABEL", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_BRIGHTNESS", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_CONTRAST", 
    "COLORSETTINGS_TAB_CUSTOMSETTINGS_SATURATION", 
    "COLORSETTINGS_TAB_DEFAULT", 
    "COLORSETTINGS_TAB_FILTERS", 
    "COLORSETTINGS_TAB_FILTERS_INTENSITY", 
    "COLORSETTINGS_VIEW_AFTER", 
    "COLORSETTINGS_VIEW_BEFORE", 
    "COLORSETTINGS_VIEW_CLOSEBTN", 
    "COLORSETTINGS_VIEW_DESCRIPTION", 
    "COLORSETTINGS_VIEW_HEADER", 
    "COLORSETTINGS_VIEW_RESETBTN", 
    "COLORSETTINGS_VIEW_SUBTITLE", 
    "CURSORTITLE", 
    "CURSOR_ARCADETITLE", 
    "CURSOR_ARMORFLASHLIGHT", 
    "CURSOR_ARTYTITLE", 
    "CURSOR_CONTOURIMPENETRABLEZONE", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURIMPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURLABEL", 
    "CURSOR_CONTOURPENETRABLEZONE", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE0", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE1", 
    "CURSOR_CONTOURPENETRABLEZONE_TYPE2", 
    "CURSOR_CONTOURTITLE", 
    "CURSOR_CONTOUR_TYPE0", 
    "CURSOR_CONTOUR_TYPE0_TOOLTIP", 
    "CURSOR_CONTOUR_TYPE1", 
    "CURSOR_CONTOUR_TYPE1_TOOLTIP", 
    "CURSOR_OVERLAPCONTOUR", 
    "CURSOR_OVERLAPCONTOURLABEL", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_ATTENTION", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_BODY", 
    "CURSOR_OVERLAPCONTOUR_TOOLTIP_HEADER", 
    "CURSOR_SERVERAIM", 
    "CURSOR_SNIPPERTITLE", 
    "CUSTOM_AA_MODE", 
    "CUSTOM_AA_MODE_DESCRIPTION", 
    "DEFAULTBTN", 
    "DEFAULTNAMEPREFIX", 
    "DRR_AUTOSCALER_ENABLED", 
    "DRR_AUTOSCALER_ENABLED_DESCRIPTION", 
    "DYNAMICCAMERA", 
    "DYNAMICFOV", 
    "DYNAMICFOV_DESCRIPTION", 
    "DYNAMICRENDERER", 
    "DYNAMICRENDERER_DESCRIPTION", 
    "EDGEDETECTAA", 
    "EFFECTS_QUALITY", 
    "EFFECTS_QUALITY_DESCRIPTION", 
    "FAR_PLANE", 
    "FAR_PLANE_DESCRIPTION", 
    "FEEDBACK", 
    "FEEDBACK_TAB_BATTLEBORDERMAP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ALLSITUATIONALPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ASSISTSTUN", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTURE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BASECAPTUREDROP", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_BLOCKEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYBURNING", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYCRITICALHIT", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTION", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYDETECTIONDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYHPDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYKILL", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYRAMATTACK", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_ENEMYTRACKDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_EVENTNAME", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDCRITS", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_SHOWINBATTLE", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_VEHICLEINFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_CHECKBOX_WORLDCOLLISION", 
    "FEEDBACK_TAB_BATTLEEVENTS_INFO", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_BATTLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_CREWPERKS", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_INFORMATION", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_NEGATIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_POSITIVE", 
    "FEEDBACK_TAB_BATTLEEVENTS_LABEL_VISIBLEEVENTS", 
    "FEEDBACK_TAB_BATTLEEVENTS_RECEIVEDDAMAGE", 
    "FEEDBACK_TAB_BORDERMAP_HIDEBORDERWARNING", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALT", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYS", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_ALWAYSHIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_HIDE", 
    "FEEDBACK_TAB_BORDERMAP_SHOWMODE_LABEL", 
    "FEEDBACK_TAB_BORDERMAP_TYP

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.getGraphicsSettingsOption

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SETTINGS.py", 
    "first_line": 944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_acoustictype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SETTINGS.py", 
    "first_line": 914, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_physicsquality_options

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SETTINGS.py", 
    "first_line": 934, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_sounddevice

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/SETTINGS.py", 
    "first_line": 924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.gamma_wizard.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- gui.Scaleform.daapi.view.common.settings.gamma_wizard.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.as_initDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onChangeGamma (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.onReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta.updateTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._GammaWizardView__onExternalBackgroundAlphaChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onChangeGamma (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.onReset (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView.updateTexture (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — INHERITS → gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.GammaWizardView — INHERITS → gui.Scaleform.daapi.view.meta.GammaWizardViewMeta.GammaWizardViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.LayerVisibilityMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.getGraphicsSettingsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_acoustictype (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_physicsquality_options (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS.sounds_sounddevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard.SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.settings.gamma_wizard — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:42Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
