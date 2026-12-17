# gui.shared.events runtime API

- Module: gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:43Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "Achievements20Event", 
    "AmmunitionInjectEvent", 
    "AmmunitionPanelViewEvent", 
    "AmmunitionSetupViewEvent", 
    "AppLifeCycleEvent", 
    "ArgsEvent", 
    "AutoInviteEvent", 
    "BackNavigationEvent", 
    "BattlePassEvent", 
    "BattleRoyalePlatoonEvent", 
    "BoostersControllerEvent", 
    "BrowserEvent", 
    "BubbleTooltipEvent", 
    "CONST_CONTAINER", 
    "CSReserveSelectEvent", 
    "CSRosterSlotSettingsWindow", 
    "CSVehicleSelectEvent", 
    "CalendarEvent", 
    "ChannelCarouselEvent", 
    "ChannelManagementEvent", 
    "ChannelWindowEvent", 
    "CloseWindowEvent", 
    "CollectionsEvent", 
    "ComponentEvent", 
    "ContactsEvent", 
    "CoolDownEvent", 
    "CustomizationEvent", 
    "DailyQuestWidgetEvent", 
    "DeathCamEvent", 
    "DestroyGuiImplViewEvent", 
    "DestroyViewEvent", 
    "DogTagsEvent", 
    "Enum", 
    "ExchangeRatesDiscountsEvent", 
    "FightButtonDisablingEvent", 
    "FightButtonEvent", 
    "FocusEvent", 
    "FullscreenModeSelectorEvent", 
    "GUICommonEvent", 
    "GUIEditorEvent", 
    "GameEvent", 
    "GameSessionEvent", 
    "GunMarkerEvent", 
    "HangarCrewWidgetViewEvent", 
    "HangarCustomizationEvent", 
    "HangarEvent", 
    "HangarSpacesSwitcherEvent", 
    "HangarVehicleEvent", 
    "HasCtxEvent", 
    "HidePopoverEvent", 
    "HideWindowEvent", 
    "ItemRemovalByDemountKitEvent", 
    "LoadGuiImplViewEvent", 
    "LoadViewEvent", 
    "LoadViewsChainEvent", 
    "LobbyHeaderControlsEvent", 
    "LobbyHeaderEvent", 
    "LobbyHeaderMenuEvent", 
    "LobbySimpleEvent", 
    "LoginEvent", 
    "LoginEventEx", 
    "LootBoxSystemEvent", 
    "ManualEvent", 
    "MarkersManagerEvent", 
    "MessengerEvent", 
    "MissionsEvent", 
    "MissionsViewEvent", 
    "ModeSelectorPopoverEvent", 
    "ModeSubSelectorEvent", 
    "NavigationEvent", 
    "OpenLinkEvent", 
    "PersonalMissionsEvent", 
    "PetObjectHoverEvent", 
    "PetSystemEvent", 
    "PlatoonDropdownEvent", 
    "PointOfInterestEvent", 
    "PrbActionEvent", 
    "PrbInvitesEvent", 
    "PreBattleChannelEvent", 
    "PreLoadViewEvent", 
    "PrebattleEvent", 
    "ProfilePageEvent", 
    "ProfileStatisticEvent", 
    "ProfileTechniqueEvent", 
    "ProgressiveRewardEvent", 
    "RadialMenuEvent", 
    "RallyWindowEvent", 
    "ReferralProgramEvent", 
    "RenameWindowEvent", 
    "RoleSkillEvent", 
    "ScalableBattleMinimapEvent", 
    "SeniorityAwardsEvent", 
    "SharedEvent", 
    "ShopEvent", 
    "ShowDialogEvent", 
    "StateEvent", 
    "StorageEvent", 
    "StrongholdEvent", 
    "TechnicalMaintenanceEvent", 
    "TrainingEvent", 
    "TrainingSettingsEvent", 
    "TutorialEvent", 
    "UserMissionsEvent", 
    "VehicleBuyEvent", 
    "ViewEventType", 
    "ViewReadyEvent", 
    "WGNCShowItemEvent", 
    "_ViewEvent", 
    "_logger", 
    "absolute_import", 
    "coolDownEventParams", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

### gui.shared.events.Achievements20Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACHIEVEMENT_EARNED", 
    "ACHIEVEMENT_EARNED_SHOWNED", 
    "CHANGE_GF_VIEW", 
    "CLOSE_EDIT_VIEW", 
    "CLOSE_SUMMARY_VIEW", 
    "LAYOUT_CHANGED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.AmmunitionInjectEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INVALIDATE_INJECT_VIEW"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.AmmunitionPanelViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "SECTION_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.AmmunitionSetupViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "GF_RESIZED", 
    "HINT_ZONE_ADD", 
    "HINT_ZONE_CLICK", 
    "HINT_ZONE_HIDE", 
    "UPDATE_TTC"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.AppLifeCycleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CREATING", 
    "DESTROYED", 
    "INITIALIZED", 
    "INITIALIZING", 
    "ns"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.AppLifeCycleEvent.ns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.events.AppLifeCycleEvent"
}

### gui.shared.events.ArgsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_ARGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.AutoInviteEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INVITE_RECEIVED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.BackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.BattlePassEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AWARD_VIEW_CLOSE", 
    "BUYING_THINGS", 
    "ON_FINISH_BATTLE_PASS_PURCHASE", 
    "ON_PAUSE", 
    "ON_PREVIEW_PROGRESSION_STYLE_CLOSE", 
    "ON_PURCHASE_LEVELS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.BattleRoyalePlatoonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LEAVED_PLATOON"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.BoostersControllerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_GAMEMODE_STATUS"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.BrowserEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BROWSER_CREATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.BubbleTooltipEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHOW", 
    "getDuration", 
    "getMessage"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.BubbleTooltipEvent.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.BubbleTooltipEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.BubbleTooltipEvent.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.BubbleTooltipEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.events.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.CSReserveSelectEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RESERVE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.CSRosterSlotSettingsWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "APPLY_SLOT_SETTINGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.CSVehicleSelectEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.CalendarEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DATE_SELECTED", 
    "MONTH_CHANGED", 
    "getTimestamp"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.CalendarEvent.getTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.CalendarEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.ChannelCarouselEvent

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

### gui.shared.events.ChannelManagementEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MESSAGE_FADING_ENABLED", 
    "REGISTER_BATTLE", 
    "REQUEST_TO_ACTIVATE", 
    "REQUEST_TO_ADD", 
    "REQUEST_TO_CHANGE", 
    "REQUEST_TO_DEACTIVATE", 
    "REQUEST_TO_EXIT", 
    "REQUEST_TO_REMOVE", 
    "REQUEST_TO_SHOW", 
    "UNREGISTER_BATTLE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ChannelWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_WINDOW_MINIMIZE", 
    "ON_WINDOW_POPULATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.CloseWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BUY_VEHICLE_VIEW_CLOSED", 
    "ELITE_WINDOW_CLOSED", 
    "EULA_CLOSED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.CollectionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTION_INTRO_CLOSED", 
    "COLLECTION_VIEW_CLOSED", 
    "NEW_ITEM_SHOWN", 
    "TAB_COUNTER_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ComponentEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMPONENT_REGISTERED", 
    "COMPONENT_UNREGISTERED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.ContactsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CREATE_CONTACT_NOTE", 
    "EDIT_CONTACT_NOTE", 
    "EDIT_GROUP", 
    "REMOVE_GROUP"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.CoolDownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.CustomizationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE", 
    "ON_RARITY_REWARD_SCREEN_CLOSED", 
    "SHOW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.DailyQuestWidgetEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_QUESTS_VISIBILITY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.DestroyGuiImplViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.DestroyViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.DogTagsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COUNTERS_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.Enum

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

### gui.shared.events.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.Enum", 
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

### gui.shared.events.ExchangeRatesDiscountsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_PERSONAL_DISCOUNT_VIEWED", 
    "ON_SELECTED_AMOUNT_CHANGED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.FightButtonDisablingEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "FIGHT_BUTTON_DISABLE"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.FightButtonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "FIGHT_BUTTON_UPDATE"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.FocusEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COMPONENT_FOCUSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.FullscreenModeSelectorEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.GUICommonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOBBY_VIEW_LOADED", 
    "LOBBY_VIEW_LOADING"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.GUIEditorEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "HIDE_GUIEditor"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.GameEvent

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

### gui.shared.events.GameSessionEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_KICK_NOTIFICATION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.GunMarkerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UPDATE_PIERCING_DATA", 
    "UPDATE_TRACKED_GUN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HangarCrewWidgetViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "GF_RESIZED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HangarCustomizationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_VEHICLE_MODEL_TRANSFORM", 
    "RESET_VEHICLE_MODEL_TRANSFORM"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HangarEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UPDATE_ALERT_MESSAGE", 
    "UPDATE_PREBATTLE_ENTITY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.HangarSpacesSwitcherEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SWITCH_TO_HANGAR_SPACE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HangarVehicleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_CONTEXT_MENU_CLICKED", 
    "ON_HERO_TANK_DESTROY", 
    "ON_HERO_TANK_LOADED", 
    "ON_PLATOON_TANK_DESTROY", 
    "ON_PLATOON_TANK_LOADED", 
    "PLATOON_TANK_MARKER", 
    "SELECT_VEHICLE_IN_HANGAR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.HidePopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.HideWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "HIDE_BATTLE_RESULT_WINDOW", 
    "HIDE_BATTLE_SESSION_WINDOW", 
    "HIDE_BROWSER_WINDOW", 
    "HIDE_LEGAL_INFO_WINDOW", 
    "HIDE_MISSIONS_PAGE_VIEW", 
    "HIDE_MISSION_DETAILS_VIEW", 
    "HIDE_OVERLAY_BROWSER_VIEW", 
    "HIDE_PERSONAL_MISSION_DETAILS_VIEW", 
    "HIDE_ROSTER_SLOT_SETTINGS_WINDOW", 
    "HIDE_SPECIAL_BATTLE_WINDOW", 
    "HIDE_UNIT_WINDOW", 
    "HIDE_VEHICLE_PREVIEW", 
    "HIDE_VEHICLE_SELECTOR_WINDOW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ItemRemovalByDemountKitEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CANCELED", 
    "DECLARED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.LoadGuiImplViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.LoadViewsChainEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.LobbyHeaderControlsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISABLE", 
    "ENABLE"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.LobbyHeaderEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "TOGGLE_VISIBILITY"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.LobbyHeaderMenuEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "UPDATE_PREBATTLE_CONTROLS"
  ], 
  "bases": [
    "gui.shared.events.LobbySimpleEvent"
  ]
}

### gui.shared.events.LobbySimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.LoginEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.LoginEventEx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_LOGIN_QUEUE_CLOSED", 
    "SWITCH_LOGIN_QUEUE_TO_AUTO"
  ], 
  "bases": [
    "gui.shared.events.LoginEvent"
  ]
}

### gui.shared.events.LootBoxSystemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_STATISTICS_RESET", 
    "OPENING_ERROR"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ManualEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHAPTER_CLOSED", 
    "CHAPTER_OPENED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.MarkersManagerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MARKERS_CREATED", 
    "getMarkersManager"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.MarkersManagerEvent.getMarkersManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.MarkersManagerEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.MessengerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.MissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_ACTIVATE", 
    "ON_DEACTIVATE", 
    "ON_FILTER_CHANGED", 
    "ON_FILTER_CLOSED", 
    "ON_GROUPS_DATA_CHANGED", 
    "ON_TAB_CHANGED", 
    "PAGE_INVALIDATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.MissionsViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENTS_FULL_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.ModeSelectorPopoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ModeSubSelectorEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_VISIBILITY", 
    "CLICK_PROCESSING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.shared.events.OpenLinkEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.PersonalMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "NEXT_QUEST_SELECTED", 
    "ON_AWARD_SCEEN_CLOSE", 
    "ON_AWARD_SCEEN_OPEN", 
    "ON_DETAILS_VIEW_CLOSE", 
    "ON_DETAILS_VIEW_OPEN", 
    "UPDATE_AWARD_SCREEN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PetObjectHoverEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HOVER_IN", 
    "HOVER_OUT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PetSystemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LAST_SEEN_SYNERGY_LEVEL_UPDATED", 
    "MEDAL_ANIMATION_SHOW", 
    "PET_OBJECT_PRESENTER_CLOSING", 
    "PET_OBJECT_PRESENTER_LOADING", 
    "PET_SEQUENCE", 
    "SEEN_IN_STORAGE_PET_IDS_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PlatoonDropdownEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "NAME"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PointOfInterestEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ADDED", 
    "REMOVED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PrbActionEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LEAVE", 
    "SELECT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PrbInvitesEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ACCEPT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.PreBattleChannelEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "REQUEST_TO_ADD_PRE_BATTLE_CHANNEL", 
    "REQUEST_TO_REMOVE_PRE_BATTLE_CHANNEL"
  ], 
  "bases": [
    "gui.shared.events.ChannelManagementEvent"
  ]
}

### gui.shared.events.PreLoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.shared.events.PrebattleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANIMATION_ENDED", 
    "ANIMATION_STARTED", 
    "NOT_SWITCHED", 
    "SWITCHED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ProfilePageEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "SELECT_PROFILE_ALIAS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ProfileStatisticEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ProfileTechniqueEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISPOSE", 
    "SELECT_BATTLE_TYPE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ProgressiveRewardEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "WIDGET_WAS_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.RadialMenuEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RADIAL_MENU_ACTION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.RallyWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "ON_CLOSE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ReferralProgramEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DISABLE_REFERRAL_PROGRAM", 
    "REFERRAL_PROGRAM_ACTIVATED", 
    "REFERRAL_PROGRAM_DEACTIVATED", 
    "SHOW_REFERRAL_PROGRAM_WINDOW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.RenameWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RENAME_WINDOW"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.RoleSkillEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COUNTER_CHANGED", 
    "STATE_CHANGED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ScalableBattleMinimapEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BORDERS_UPDATED", 
    "ZOOM_UPDATED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.SeniorityAwardsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ON_ENTRY_VIEW_LOADED", 
    "ON_REWARD_VIEW_CLOSED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.SharedEvent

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

### gui.shared.events.ShopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIRM_TRADE_IN", 
    "SELECT_RENT_TERM", 
    "SHOP_ACTIVATED", 
    "SHOP_DATA_UNAVAILABLE", 
    "SHOP_DEACTIVATED", 
    "SHOP_ON_TIMER"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ShowDialogEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "SHOW_BUTTON_DLG", 
    "SHOW_CHECK_BOX_DIALOG", 
    "SHOW_CONFIRM_BOOSTER", 
    "SHOW_CONFIRM_C11N_BUY_DIALOG", 
    "SHOW_CONFIRM_C11N_SELL_DIALOG", 
    "SHOW_CONFIRM_MODULE", 
    "SHOW_CONFIRM_ORDER_DIALOG", 
    "SHOW_CYBER_SPORT_DIALOG", 
    "SHOW_EXCHANGE_DIALOG", 
    "SHOW_EXCHANGE_DIALOG_MODAL", 
    "SHOW_ICON_DIALOG", 
    "SHOW_ICON_PRICE_DIALOG", 
    "SHOW_PM_CONFIRMATION_DIALOG", 
    "SHOW_SIMPLE_DLG", 
    "SHOW_SYSTEM_MESSAGE_DIALOG", 
    "SHOW_USE_AWARD_SHEET_DIALOG"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.events.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.StorageEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SELECT_MODULE_FOR_SELL", 
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.StrongholdEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STRONGHOLD_ACTIVATED", 
    "STRONGHOLD_DATA_UNAVAILABLE", 
    "STRONGHOLD_DEACTIVATED", 
    "STRONGHOLD_LOADED", 
    "STRONGHOLD_ON_TIMER", 
    "STRONGHOLD_VEHICLES_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.TechnicalMaintenanceEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "RESET_EQUIPMENT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.TrainingEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RETURN_TO_TRAINING_ROOM", 
    "SHOW_EPIC_TRAINING_LIST", 
    "SHOW_TRAINING_LIST"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.TrainingSettingsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "UPDATE_EPIC_TRAINING_SETTINGS", 
    "UPDATE_TRAINING_SETTINGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.TutorialEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IMPORTANT_HINT_SHOWING", 
    "ON_ANIMATION_COMPLETE", 
    "ON_COMPONENT_FOUND", 
    "ON_COMPONENT_LOST", 
    "ON_TRIGGER_ACTIVATED", 
    "START_TRAINING", 
    "STOP_TRAINING", 
    "UPDATE_TUTORIAL_HINTS", 
    "getState"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.TutorialEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.TutorialEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.UserMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.VehicleBuyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.events.ViewReadyEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.WGNCShowItemEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CLOSE_POLL_WINDOW", 
    "SHOW_BASIC_WINDOW", 
    "SHOW_POLL_WINDOW", 
    "getNotID", 
    "getTarget"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.shared.events.WGNCShowItemEvent.getNotID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.WGNCShowItemEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.WGNCShowItemEvent.getTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.WGNCShowItemEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/events.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events._ViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.shared.events._logger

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

### gui.shared.events.coolDownEventParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

coolDownEventParams(eventType, requestScope, actionId)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "actionId", 
    "eventType", 
    "requestScope"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.events.coolDownEventParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.events.coolDownEventParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.coolDownEventParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new coolDownEventParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.events.coolDownEventParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.events.coolDownEventParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new coolDownEventParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.events.coolDownEventParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.events.coolDownEventParams.actionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.events.coolDownEventParams"
}

### gui.shared.events.coolDownEventParams.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.events.coolDownEventParams"
}

### gui.shared.events.coolDownEventParams.requestScope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.events.coolDownEventParams"
}

### gui.shared.events.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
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

- gui.shared.events.Achievements20Event — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.AmmunitionInjectEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.AmmunitionPanelViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.AmmunitionSetupViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.AppLifeCycleEvent — DECLARES_PROPERTY → gui.shared.events.AppLifeCycleEvent.ns (Runtime property descriptor)
- gui.shared.events.AppLifeCycleEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.ArgsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.AutoInviteEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.BackNavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.BattlePassEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.BattleRoyalePlatoonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.BoostersControllerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.BrowserEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.BubbleTooltipEvent — DECLARES_METHOD → gui.shared.events.BubbleTooltipEvent.getDuration (Runtime class dictionary)
- gui.shared.events.BubbleTooltipEvent — DECLARES_METHOD → gui.shared.events.BubbleTooltipEvent.getMessage (Runtime class dictionary)
- gui.shared.events.BubbleTooltipEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — DECLARES_METHOD → gui.shared.events.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.events.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.events.CSReserveSelectEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.CSRosterSlotSettingsWindow — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.CSVehicleSelectEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.CalendarEvent — DECLARES_METHOD → gui.shared.events.CalendarEvent.getTimestamp (Runtime class dictionary)
- gui.shared.events.CalendarEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.ChannelCarouselEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.ChannelManagementEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ChannelWindowEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.CloseWindowEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.CollectionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ComponentEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.ContactsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.CoolDownEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.CustomizationEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.DailyQuestWidgetEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.DestroyGuiImplViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.DestroyViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.DogTagsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.Enum — DECLARES_METHOD → gui.shared.events.Enum._convert (Runtime class dictionary)
- gui.shared.events.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.events.ExchangeRatesDiscountsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.FightButtonDisablingEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.FightButtonEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.FocusEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.FullscreenModeSelectorEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.GUICommonEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.GUIEditorEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.GameEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.GameSessionEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.GunMarkerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HangarCrewWidgetViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HangarCustomizationEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HangarEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.HangarSpacesSwitcherEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HangarVehicleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.HidePopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.HideWindowEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ItemRemovalByDemountKitEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.LoadGuiImplViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.LoadViewsChainEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.LobbyHeaderControlsEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.LobbyHeaderEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.LobbyHeaderMenuEvent — INHERITS → gui.shared.events.LobbySimpleEvent (Runtime class __bases__)
- gui.shared.events.LobbySimpleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.LoginEventEx — INHERITS → gui.shared.events.LoginEvent (Runtime class __bases__)
- gui.shared.events.LoginEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.LootBoxSystemEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ManualEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.MarkersManagerEvent — DECLARES_METHOD → gui.shared.events.MarkersManagerEvent.getMarkersManager (Runtime class dictionary)
- gui.shared.events.MarkersManagerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.MessengerEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.MissionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.MissionsViewEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.ModeSelectorPopoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ModeSubSelectorEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.shared.events.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.OpenLinkEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.PersonalMissionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PetObjectHoverEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PetSystemEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PlatoonDropdownEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PointOfInterestEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PrbActionEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PrbInvitesEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.PreBattleChannelEvent — INHERITS → gui.shared.events.ChannelManagementEvent (Runtime class __bases__)
- gui.shared.events.PreLoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.shared.events.PrebattleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ProfilePageEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ProfileStatisticEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ProfileTechniqueEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ProgressiveRewardEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.RadialMenuEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.RallyWindowEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ReferralProgramEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.RenameWindowEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.RoleSkillEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ScalableBattleMinimapEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.SeniorityAwardsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.events.ShopEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ShowDialogEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.StateEvent — DECLARES_METHOD → gui.shared.events.StateEvent.getArgument (Runtime class dictionary)
- gui.shared.events.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.events.StorageEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.StrongholdEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.TechnicalMaintenanceEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.TrainingEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.TrainingSettingsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.TutorialEvent — DECLARES_METHOD → gui.shared.events.TutorialEvent.getState (Runtime class dictionary)
- gui.shared.events.TutorialEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.UserMissionsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.VehicleBuyEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.events.ViewReadyEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events.WGNCShowItemEvent — DECLARES_METHOD → gui.shared.events.WGNCShowItemEvent.getNotID (Runtime class dictionary)
- gui.shared.events.WGNCShowItemEvent — DECLARES_METHOD → gui.shared.events.WGNCShowItemEvent.getTarget (Runtime class dictionary)
- gui.shared.events.WGNCShowItemEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.shared.events._ViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.shared.events.coolDownEventParams — DECLARES_METHOD → gui.shared.events.coolDownEventParams._asdict (Runtime class dictionary)
- gui.shared.events.coolDownEventParams — DECLARES_METHOD → gui.shared.events.coolDownEventParams._make (Runtime class dictionary)
- gui.shared.events.coolDownEventParams — DECLARES_METHOD → gui.shared.events.coolDownEventParams._replace (Runtime class dictionary)
- gui.shared.events.coolDownEventParams — DECLARES_PROPERTY → gui.shared.events.coolDownEventParams.actionId (Runtime property descriptor)
- gui.shared.events.coolDownEventParams — DECLARES_PROPERTY → gui.shared.events.coolDownEventParams.eventType (Runtime property descriptor)
- gui.shared.events.coolDownEventParams — DECLARES_PROPERTY → gui.shared.events.coolDownEventParams.requestScope (Runtime property descriptor)
- gui.shared.events.coolDownEventParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.events — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.events — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:43Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 135 relationships.
