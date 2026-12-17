# gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:20Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "BoundMethodWeakref", 
    "EVENT_BUS_SCOPE", 
    "FORTIFICATIONS", 
    "IBrowserController", 
    "LOG_ERROR", 
    "POP_UP_CRITERIA", 
    "StrongholdBattlesListView", 
    "StrongholdBattlesListViewMeta", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "absolute_import", 
    "adisp_process", 
    "createStrongholdsWebHandlers", 
    "dependency", 
    "events", 
    "getStrongholdBattlesListUrl"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.BoundMethodWeakref

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 130, 
  "attribute_names": [
    "BATTLEQUEUE_CLANPOSITION", 
    "BATTLEQUEUE_POSITION", 
    "BATTLEQUEUE_SEARCHENEMY", 
    "BATTLEQUEUE_WAITBATTLE", 
    "BATTLEQUEUE_YOURTEAM", 
    "CLANLISTWINDOW_TABLE_MEMBERNAME", 
    "CLANLISTWINDOW_TABLE_MONTHMINING", 
    "CLANLISTWINDOW_TABLE_ROLE", 
    "CLANLISTWINDOW_TABLE_WEEKMINING", 
    "DISCONNECTED_WARNING", 
    "DISCONNECTED_WARNINGDESCRIPTIONCENTERUNAVAILABLE", 
    "DISCONNECTED_WARNINGDESCRIPTIONROAMING", 
    "FORTBATTLEROOM_LISTHEADER_CLANPLAYERS", 
    "FORTBATTLEROOM_LISTHEADER_LEGIONARIESPLAYERS", 
    "FORTVEHPOPOVER_BTNSAVE", 
    "INSPIRE_INSPIRED", 
    "INSPIRE_INSPIRING", 
    "MAINWINDOW_MAINTENANCE_BODY", 
    "MAINWINDOW_MAINTENANCE_BUTTON", 
    "MAINWINDOW_MAINTENANCE_HEADER", 
    "ORDERS_ADDITIONAL_BRIEFING_2_0", 
    "ORDERS_COMBAT_PAYMENTS_2_0", 
    "ORDERS_MILITARY_EXERCISES_2_0", 
    "ORDERS_TACTICAL_TRAINING_2_0", 
    "RESERVES_TOOLTIP_ADDITIONALAPPLYEFFECT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_ARTILLERYSUPPORT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_INSPIRE", 
    "RESERVES_TOOLTIP_DISABLEDINBATTLE", 
    "RESERVES_TOOLTIP_DISABLEDREQUISITION", 
    "RESERVES_TOOLTIP_EMPTY", 
    "RESERVES_TOOLTIP_INSTORAGE", 
    "RESERVES_TOOLTIP_LEVEL", 
    "RESERVES_TOOLTIP_MAINAPPLYEFFECT", 
    "RESERVES_TOOLTIP_READYTOSELECT", 
    "RESERVES_TOOLTIP_SELECTED", 
    "RESERVES_TOOLTIP_WITHOUTPERMISSION", 
    "RESERVES_TOOLTIP_WITHPERMISSION", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "ROSTER_CLANMEMBERSNOTENOUGH", 
    "SORTIE_INTROVIEW_FORTBATTLES_AVAILABLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_ENDOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETODAY", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETOMORROW", 
    "SORTIE_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "SORTIE_INTROVIEW_TITLE", 
    "SORTIE_LISTVIEW_ENTERBTN", 
    "SORTIE_LISTVIEW_ENTERTEXT", 
    "SORTIE_LISTVIEW_NOTSELECTED", 
    "SORTIE_LISTVIEW_TEAMMEMBERS", 
    "SORTIE_LISTVIEW_TEAMVEHICLESSTUB", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY_SEARCH", 
    "SORTIE_ROOM_CANDIDATES", 
    "SORTIE_ROOM_CHAT", 
    "SORTIE_ROOM_DESCRIPTION", 
    "SORTIE_ROOM_FIGHT", 
    "SORTIE_ROOM_INVITEFRIENDS", 
    "SORTIE_ROOM_LEAVEBTN", 
    "SORTIE_ROOM_LEVEL", 
    "SORTIE_ROOM_MEMBERS", 
    "SORTIE_ROOM_NOTREADY", 
    "SORTIE_ROOM_READY", 
    "SORTIE_ROOM_TITLE", 
    "SORTIE_SLOT_EMPTYSLOT", 
    "SORTIE_SLOT_TAKEPLACE", 
    "SORTIE_VEHICLESELECTOR_DESCRIPTION", 
    "STRONGHOLDBUILDS_DIRECTION", 
    "STRONGHOLDBUILDS_DIRECTIONENEMY", 
    "STRONGHOLDBUILDS_DIRECTION_A", 
    "STRONGHOLDBUILDS_DIRECTION_B", 
    "STRONGHOLDBUILDS_DIRECTION_C", 
    "STRONGHOLDBUILDS_DIRECTION_D", 
    "STRONGHOLDBUILDS_MAPNAME", 
    "STRONGHOLDBUILDS_MAPUNKNOWN", 
    "STRONGHOLDBUILDS_POINT1", 
    "STRONGHOLDBUILDS_POINT2", 
    "STRONGHOLDBUILDS_POINT3", 
    "STRONGHOLDBUILDS_POINT4", 
    "STRONGHOLDBUILDS_POINT5", 
    "STRONGHOLDBUILDS_POINT6", 
    "STRONGHOLDBUILDS_REWARDFIRSTTIME", 
    "STRONGHOLDBUILDS_REWARDPOINT1", 
    "STRONGHOLDBUILDS_REWARDPOINT2", 
    "STRONGHOLDBUILDS_REWARDPOINT3", 
    "STRONGHOLDBUILDS_REWARDPOINT4", 
    "STRONGHOLDBUILDS_REWARDPOINT5", 
    "STRONGHOLDBUILDS_REWARDPOINT6", 
    "STRONGHOLDBUILDS_REWARDREQUISITION", 
    "STRONGHOLDBUILDS_TOTALDESCRIPTION", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLESTATUS", 
    "STRONGHOLDBUTTONS_MAKEVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEVISIBLESTATUS", 
    "STRONGHOLDDIRECTION_A", 
    "STRONGHOLDDIRECTION_B", 
    "STRONGHOLDDIRECTION_C", 
    "STRONGHOLDDIRECTION_D", 
    "STRONGHOLDDIRECTION_ENUM", 
    "STRONGHOLDINFO_SORTIE", 
    "STRONGHOLDINFO_STRONGHOLD", 
    "STRONGHOLDMAP_RANDOMMAP", 
    "STRONGHOLDPOPOVER_COMMANDERHEADER", 
    "STRONGHOLDPOPOVER_HEADER", 
    "STRONGHOLDRESERVE_BOOST", 
    "STRONGHOLDRESERVE_HEAVYTRUCKS", 
    "STRONGHOLDRESERVE_REQUISITION", 
    "STRONGHOLDRESERVE_SUPPORT", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITION", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITIONREQUISITION", 
    "STRONGHOLDRESERVE_TOOLTIP_HEAVYTRUCKSACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_REQUISITIONACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_SUPPORTACTIVATION", 
    "STRONGHOLDSLOT_SELECTEDVEHICLESCOUNT", 
    "STRONGHOLDTABLE_RATING", 
    "STRONGHOLDTABLE_ROSTER", 
    "STRONGHOLDTABLE_TECH", 
    "STRONGHOLDTITLE_SORTIE", 
    "STRONGHOLDTITLE_STRONGHOLD", 
    "STRONGHOLDTOOLTIPS_CROSSSWORDS", 
    "STRONGHOLDTOOLTIPS_FORTTITLE", 
    "STRONGHOLDTOOLTIPS_HOURS", 
    "STRONGHOLDTOOLTIPS_MINUTS", 
    "STRONGHOLDTOOLTIPS_SORTIETITLE", 
    "STRONGHOLD_TEAMHEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "UNIT_WINDOW_WILLSEARCHPLAYERS", 
    "getDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS.getDirection

- Kind: method
- Signature: (cls, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "direction"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/FORTIFICATIONS.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.addFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.delBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.getAllBrowsers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.getBrowser

- Kind: method
- Signature: (self, browserID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 17, 
    "argument_names": [
      "self", 
      "url", 
      "title", 
      "showActionBtn", 
      "showWaiting", 
      "browserID", 
      "isAsync", 
      "browserSize", 
      "isDefault", 
      "callback", 
      "showCloseBtn", 
      "useBrowserWindow", 
      "isModal", 
      "showCreateWaiting", 
      "handlers", 
      "showBrowserCallback", 
      "isSolidBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "True", 
      "", 
      "False", 
      "", 
      "True", 
      "", 
      "False", 
      "True", 
      "False", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.removeFilterHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.LOG_ERROR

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

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.POP_UP_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UNIQUE_NAME", 
    "VIEW_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_StrongholdBattlesListView__loadBrowser", 
    "_StrongholdBattlesListView__showBrowser", 
    "_StrongholdBattlesListView__updateSkipEscape", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "addChildBrowserAlias", 
    "browserCtrl", 
    "onFocusChange", 
    "updateBrowser", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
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

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__updateSkipEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.addChildBrowserAlias

- Kind: method
- Signature: (self, browserAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "browserAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.updateBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/fortifications/components/stronghold_battles_list_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onFocusChange", 
    "updateBrowser"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StrongholdBattlesListViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta.updateBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/StrongholdBattlesListViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.adisp_process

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

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.createStrongholdsWebHandlers

- Kind: function
- Signature: (onBrowserOpen=, onBrowserClose=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "onBrowserOpen", 
      "onBrowserClose"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/strongholds/web_handlers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.getStrongholdBattlesListUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/clans/clan_helpers.py", 
    "first_line": 904, 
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

- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.BoundMethodWeakref — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.FORTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.delBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.getBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.IBrowserController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.POP_UP_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta.updateBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._StrongholdBattlesListView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.addChildBrowserAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.updateBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.StrongholdBattlesListView — INHERITS → gui.Scaleform.daapi.view.meta.StrongholdBattlesListViewMeta.StrongholdBattlesListViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.components.stronghold_battles_list_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:20Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
