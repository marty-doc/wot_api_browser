# gui.impl.lobby.platoon.platoon_config runtime API

- Module: gui.impl.lobby.platoon.platoon_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:35Z
- Symbols: 187
- Resources: 0

## Runtime symbols

### gui.impl.lobby.platoon.platoon_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_EPIC", 
    "BattleRoyaleMembersView", 
    "DEFAULT_LAYOUTS_KEY", 
    "EPlatoonLayout", 
    "Enum", 
    "EpicMembersView", 
    "EventMembersView", 
    "MapboxMembersView", 
    "MembersWindow", 
    "PLATOON_VIEW_BY_PRB_TYPE", 
    "PRB_TYPE_TO_SEARCH_VIEW_CONTENT_FACTORY", 
    "PRB_TYPE_TO_WELCOME_VIEW_CONTENT_FACTORY", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_VEH_CRITERIA", 
    "PlatoonLayout", 
    "Position", 
    "PrbEntityInfo", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_TO_PREBATTLE_ACTION_NAME", 
    "R", 
    "RANDOM_VEHICLE_CRITERIA", 
    "REQ_CRITERIA", 
    "SearchView", 
    "SearchWindow", 
    "SelectionWindow", 
    "SoftException", 
    "SquadInfo", 
    "SquadMembersView", 
    "WelcomeView", 
    "_logger", 
    "addPlatoonLayoutData", 
    "addPlatoonSearchViewByPrbType", 
    "addPlatoonViewByPrbType", 
    "addPlatoonWelcomeViewByPrbType", 
    "addQueueTypeToPrbSquadActionName", 
    "buildCurrentLayouts", 
    "ePlatoonLayouts", 
    "logging", 
    "namedtuple"
  ]
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser

- Kind: method
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView"
}

### gui.impl.lobby.platoon.platoon_config.DEFAULT_LAYOUTS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.platoon.platoon_config.EPlatoonLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MEMBER", 
    "SEARCH", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.platoon.platoon_config.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.lobby.platoon.platoon_config.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Enum"
}

### gui.impl.lobby.platoon.platoon_config.EpicMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.platoon.platoon_config.EpicMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EpicMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EpicMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EpicMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EventMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.impl.lobby.platoon.platoon_config.EventMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EventMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EventMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

### gui.impl.lobby.platoon.platoon_config.EventMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.EventMembersView"
}

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

### gui.impl.lobby.platoon.platoon_config.MapboxMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.MapboxMembersView"
}

### gui.impl.lobby.platoon.platoon_config.MembersWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_MembersWindow__platoonCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.platoon_config.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.platoon_config.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PlatoonLayout(layoutID, windowClass)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "layoutID", 
    "windowClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PlatoonLayout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PlatoonLayout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

### gui.impl.lobby.platoon.platoon_config.PlatoonLayout.windowClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PlatoonLayout"
}

### gui.impl.lobby.platoon.platoon_config.Position

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Position(x, y)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.platoon.platoon_config.Position._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

### gui.impl.lobby.platoon.platoon_config.Position._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Position object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

### gui.impl.lobby.platoon.platoon_config.Position._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Position object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

### gui.impl.lobby.platoon.platoon_config.Position.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

### gui.impl.lobby.platoon.platoon_config.Position.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.Position"
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrbEntityInfo(queueType, prebattleType)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "prebattleType", 
    "queueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrbEntityInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrbEntityInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.prebattleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

### gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.queueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.PrbEntityInfo"
}

### gui.impl.lobby.platoon.platoon_config.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.platoon.platoon_config.RANDOM_VEHICLE_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA"
}

### gui.impl.lobby.platoon.platoon_config.SearchView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "QUEUE_INFO_UPDATE_TIME", 
    "_SearchView__addListeners", 
    "_SearchView__askForPlayerQueueInfo", 
    "_SearchView__cancelSearch", 
    "_SearchView__initButtons", 
    "_SearchView__onOutsideClick", 
    "_SearchView__onQueueInfoReceived", 
    "_SearchView__platoonCtrl", 
    "_SearchView__removeListeners", 
    "_SearchView__updateEstimatedTime", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_layoutID", 
    "_onLoading", 
    "_setBackgroundImage", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "resetState", 
    "searchTimestamp", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__askForPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onQueueInfoReceived

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__updateEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._setBackgroundImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView.resetState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchView"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SearchWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow.preBattleView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SearchWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SearchWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_SelectionWindow__platoonCtrl", 
    "_finalize", 
    "_onContentReady", 
    "hide", 
    "popOverModel", 
    "preBattleView", 
    "show"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
  ]
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow._onContentReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.popOverModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.preBattleView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SelectionWindow.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SelectionWindow"
}

### gui.impl.lobby.platoon.platoon_config.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SquadInfo(platoonState, squadManStates, commanderIndex)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "commanderIndex", 
    "platoonState", 
    "squadManStates"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SquadInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SquadInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo.commanderIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo.platoonState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadInfo.squadManStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadInfo"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 78, 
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

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.SquadMembersView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_WelcomeView__lobbyContext", 
    "_WelcomeView__onAvailableTiersForSearchChanged", 
    "_WelcomeView__onCreate", 
    "_WelcomeView__onServerSettingsChange", 
    "_WelcomeView__platoonCtrl", 
    "_WelcomeView__showSettingsCallback", 
    "_WelcomeView__updateFindButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_finalize", 
    "_initButtons", 
    "_layoutID", 
    "_onFind", 
    "_onLoading", 
    "_onOutsideClick", 
    "_removeListeners", 
    "_setBattleTypeRelatedProps", 
    "_viewModelClass", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "hideSettings", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__showSettingsCallback

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__updateFindButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._initButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onFind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._onOutsideClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._setBattleTypeRelatedProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView.hideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config.WelcomeView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_config.WelcomeView"
}

### gui.impl.lobby.platoon.platoon_config._logger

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

### gui.impl.lobby.platoon.platoon_config.addPlatoonLayoutData

- Kind: function
- Signature: (prbType, layoutsData, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.addPlatoonSearchViewByPrbType

- Kind: function
- Signature: (prbType, searchView, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.addPlatoonViewByPrbType

- Kind: function
- Signature: (prbType, platoonView, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.addPlatoonWelcomeViewByPrbType

- Kind: function
- Signature: (prbType, welcomeView, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.addQueueTypeToPrbSquadActionName

- Kind: function
- Signature: (queueType, prbSquadActionName, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.buildCurrentLayouts

- Kind: function
- Signature: (prbType=default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.platoon.platoon_config.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._BattleRoyaleMembersView__sortCurrentUser (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.BattleRoyaleMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EPlatoonLayout — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.Enum — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EpicMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EpicMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EpicMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EventMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EventMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EventMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.EventMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.EventMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.MapboxMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.MapboxMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.MapboxMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.MapboxMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.MembersWindow — INHERITS → gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PREBATTLE_ACTION_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PlatoonLayout._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PlatoonLayout._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PlatoonLayout._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.PlatoonLayout.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.PlatoonLayout.windowClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PlatoonLayout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.Position — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.Position._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.Position._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.Position._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.Position — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.Position.x (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.Position — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.Position.y (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.Position — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.PrbEntityInfo._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.prebattleType (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.PrbEntityInfo.queueType (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.PrbEntityInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__askForPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__onQueueInfoReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._SearchView__updateEstimatedTime (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView._setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchView.resetState (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SearchView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SearchView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SearchWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SearchWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SearchWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SearchWindow — INHERITS → gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SelectionWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SelectionWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SelectionWindow.hide (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SelectionWindow.show (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SelectionWindow.popOverModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SelectionWindow.preBattleView (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SelectionWindow — INHERITS → gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadInfo._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadInfo._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadInfo.commanderIndex (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadInfo.platoonState (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadInfo.squadManStates (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._addSubviews (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getTitle (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWTRStatus (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._isCommander (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onFindPlayers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onHidden (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onInviteFriends (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onShown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onSwitchReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setHeaderBg (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setPlayerData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._setVehicleData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateHeader (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateMembers (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView._updateReadyButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.SquadMembersView.getPrebattleType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadMembersView._slotModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadMembersView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.SquadMembersView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onCreate (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__showSettingsCallback (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._WelcomeView__updateFindButton (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._initButtons (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._onFind (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._onOutsideClick (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView._setBattleTypeRelatedProps (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView.hideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_METHOD → gui.impl.lobby.platoon.platoon_config.WelcomeView.update (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.WelcomeView._viewModelClass (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — DECLARES_PROPERTY → gui.impl.lobby.platoon.platoon_config.WelcomeView.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_config.WelcomeView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_config — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.platoon_config — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- gui.impl.lobby.platoon.platoon_config — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:29Z | runtime_introspection | Read-only REPL inventory: 187 symbols and 179 relationships.
