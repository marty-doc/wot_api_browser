# gui.Scaleform.daapi.view.common.settings.acoustic_popover runtime API

- Module: gui.Scaleform.daapi.view.common.settings.acoustic_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:40Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.settings.acoustic_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACOUSTICS", 
    "AcousticPopover", 
    "AcousticPopoverMeta", 
    "LOG_ERROR", 
    "SETTINGS", 
    "absolute_import", 
    "acoustic_presets", 
    "makeString"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.ACOUSTICS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTION_PAUSE", 
    "ACTION_PLAY", 
    "ACTION_REPEAT", 
    "SPEAKER_ID_CENTER", 
    "SPEAKER_ID_LEFT", 
    "SPEAKER_ID_LEFT_BACK", 
    "SPEAKER_ID_LEFT_FRONT", 
    "SPEAKER_ID_RIGHT", 
    "SPEAKER_ID_RIGHT_BACK", 
    "SPEAKER_ID_RIGHT_FRONT", 
    "SPEAKER_ID_SUB", 
    "TYPE_ACOUSTICS", 
    "TYPE_ACOUSTIC_20", 
    "TYPE_ACOUSTIC_51", 
    "TYPE_ACOUSTIC_71", 
    "TYPE_AUTO", 
    "TYPE_HEADPHONES", 
    "TYPE_LAPTOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_populate", 
    "as_disposeS", 
    "onActionStart", 
    "onSpeakerClick", 
    "setEnabled", 
    "setItemsPlay", 
    "setItemsSelected", 
    "setPauseEnabled", 
    "setPlayEnabled"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.onActionStart

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.onSpeakerClick

- Kind: method
- Signature: (self, speakerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speakerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setItemsPlay

- Kind: method
- Signature: (self, speakerIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speakerIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setItemsSelected

- Kind: method
- Signature: (self, speakerIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speakerIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setPauseEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setPlayEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/acoustic_popover.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_onItemPlayS", 
    "as_onItemSelectS", 
    "as_setDataS", 
    "as_setEnableS", 
    "as_updateBtnEnabledS", 
    "onActionStart", 
    "onSpeakerClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_onItemPlayS

- Kind: method
- Signature: (self, itemsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_onItemSelectS

- Kind: method
- Signature: (self, itemsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemsID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_setEnableS

- Kind: method
- Signature: (self, isEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_updateBtnEnabledS

- Kind: method
- Signature: (self, btnId, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "btnId", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.onActionStart

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.onSpeakerClick

- Kind: method
- Signature: (self, speakerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speakerID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/AcousticPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS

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

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.getGraphicsSettingsOption

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_acoustictype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_physicsquality_options

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_sounddevice

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS", 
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

### gui.Scaleform.daapi.view.common.settings.acoustic_popover.makeString

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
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

- gui.Scaleform.daapi.view.common.settings.acoustic_popover.ACOUSTICS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_onItemPlayS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_onItemSelectS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_setEnableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.as_updateBtnEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.onActionStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta.onSpeakerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.as_disposeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.onActionStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.onSpeakerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setItemsPlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setItemsSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setPauseEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover.setPlayEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.AcousticPopover — INHERITS → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.getGraphicsSettingsOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_acoustictype (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_physicsquality_options (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS.sounds_sounddevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover.SETTINGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.acoustic_popover — IMPORTS → gui.Scaleform.daapi.view.common.settings.acoustic_presets (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:40Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
