# gui.Scaleform.daapi.view.lobby.fortifications.vo_converters runtime API

- Module: gui.Scaleform.daapi.view.lobby.fortifications.vo_converters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:05Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BitmaskHelper", 
    "FILTER_STATE", 
    "FORTIFICATIONS", 
    "FrozenVehiclesConstants", 
    "MAX_PLAYER_COUNT_ALL", 
    "PLAYER_GUI_STATUS", 
    "VEHICLE_CLASS_NAME", 
    "_convertVehClassNamesToState", 
    "_updateStrongholdEventVehicleVO", 
    "absolute_import", 
    "disableCanBeTakenButtonInSlots", 
    "g_clanCache", 
    "i18n", 
    "makeSlotsVOs", 
    "makeSortieVO", 
    "makeStrongholdVehicleVO", 
    "makeStrongholdsSlotsVOs", 
    "makeTotalLevelLabel", 
    "makeUnitStateLabel", 
    "makeVehicleVO", 
    "setFreezedInSlots", 
    "settings"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FILTER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 134, 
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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS.getDirection

- Kind: method
- Signature: (cls, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FrozenVehiclesConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL_VEHICLES_FROZEN", 
    "E_SPARE_PARTS_CHANGED", 
    "E_VEHICLE_FREEZE", 
    "E_VEHICLE_FREEZE_ALL", 
    "E_VEHICLE_UNFREEZE", 
    "E_VEHICLE_UNFREEZE_ALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.MAX_PLAYER_COUNT_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.PLAYER_GUI_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters._convertVehClassNamesToState

- Kind: function
- Signature: (vehClassNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters._updateStrongholdEventVehicleVO

- Kind: function
- Signature: (vehicleVO, frozenVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.disableCanBeTakenButtonInSlots

- Kind: function
- Signature: (slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.g_clanCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onSyncStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanDescription", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__providers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClanCache__waitForSync", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onSyncCompleted", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ClanCache__clanMotto", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeSlotsVOs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeSortieVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeStrongholdVehicleVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeStrongholdsSlotsVOs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeTotalLevelLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeUnitStateLabel

- Kind: function
- Signature: (unitState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.makeVehicleVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.setFreezedInSlots

- Kind: function
- Signature: (slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FILTER_STATE — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FORTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.FrozenVehiclesConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.PLAYER_GUI_STATUS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.fortifications.vo_converters — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:05Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 21 relationships.
