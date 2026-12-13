# gui.impl.battle.battle_page.tab_view runtime API

- Module: gui.impl.battle.battle_page.tab_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:31Z
- Symbols: 436
- Resources: 0

## Runtime symbols

### gui.impl.battle.battle_page.tab_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BattlePlayer", 
    "BattlePlayerNotFound", 
    "BigWorld", 
    "CommendationHelpers", 
    "CommendationStateEnum", 
    "CommendationsSource", 
    "CommendationsState", 
    "IAnonymizerController", 
    "IBattleSessionProvider", 
    "IBoostersStateProvider", 
    "ICommendationsController", 
    "IPlatoonController", 
    "ISettingsCore", 
    "IgnoredFindCriteria", 
    "LIVE_TAG_TYPES", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MessengerStorageDescriptor", 
    "MutedFindCriteria", 
    "Notifiable", 
    "PERSONAL_RESOURCE_ORDER", 
    "PeriodicNotifier", 
    "PlayerCtxStorage", 
    "R", 
    "REQ_CRITERIA", 
    "SoftException", 
    "TabAlias", 
    "TabView", 
    "TabViewModel", 
    "TabsAliases", 
    "UsersStorage", 
    "VEHICLE_CLASS_NAME", 
    "VOIP", 
    "VehicleTypeEnum", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "_COMMENDATIONS_STATE_TO_ENUM", 
    "_D_STATUS", 
    "_VEHICLE_TYPE_SORTING_ORDER", 
    "_VEHICLE_TYPE_SORTING_ORDER_MAP", 
    "_VEHICLE_TYPE_TO_VEHICLE_TYPE_ENUM", 
    "_logger", 
    "_playerCompositionKey", 
    "absolute_import", 
    "addEventGroup", 
    "addPersonalBoostersGroup", 
    "args2params", 
    "avatar_getter", 
    "backport", 
    "checkArenaDataProvider", 
    "contextmanager", 
    "dependency", 
    "fillPrestigeEmblemModel", 
    "g_messengerEvents", 
    "g_playerEvents", 
    "generatePersonalReserveTick", 
    "getPersonalBoosterModelDataByResourceType", 
    "getSelectedByLayout", 
    "iteritems", 
    "logging", 
    "prbInvitesProperty", 
    "settings", 
    "settings_constants", 
    "squad_finder", 
    "typing"
  ]
}

### gui.impl.battle.battle_page.tab_view.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_initialize", 
    "commendationStateModel", 
    "getAnonymizerTooltip", 
    "getAvatarSessionID", 
    "getCommendationStateModelType", 
    "getIsChatMuted", 
    "getIsCurrentPlayer", 
    "getIsInviteReceived", 
    "getIsInviteSent", 
    "getIsKiller", 
    "getIsLoaded", 
    "getIsMyPlatoon", 
    "getIsPlatoonInvitationDisabled", 
    "getIsReported", 
    "getIsVoiceActive", 
    "getIsVoiceMuted", 
    "getKills", 
    "getLiveTagAssist", 
    "getLiveTagBlock", 
    "getLiveTagDamage", 
    "getLiveTagTooltipBody", 
    "getLiveTagTooltipTitle", 
    "getPlatoon", 
    "getPrestigeEmblemModelType", 
    "getVehicleContourUrl", 
    "getVehicleId", 
    "getVehicleLevel", 
    "getVehicleName", 
    "getVehicleType", 
    "prestigeEmblemModel", 
    "setAnonymizerTooltip", 
    "setAvatarSessionID", 
    "setIsChatMuted", 
    "setIsCurrentPlayer", 
    "setIsInviteReceived", 
    "setIsInviteSent", 
    "setIsKiller", 
    "setIsLoaded", 
    "setIsMyPlatoon", 
    "setIsPlatoonInvitationDisabled", 
    "setIsReported", 
    "setIsVoiceActive", 
    "setIsVoiceMuted", 
    "setKills", 
    "setLiveTagAssist", 
    "setLiveTagBlock", 
    "setLiveTagDamage", 
    "setLiveTagTooltipBody", 
    "setLiveTagTooltipTitle", 
    "setPlatoon", 
    "setVehicleContourUrl", 
    "setVehicleId", 
    "setVehicleLevel", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.user_name_model.UserNameModel"
  ]
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.commendationStateModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getAnonymizerTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getAvatarSessionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getCommendationStateModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsChatMuted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsCurrentPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsInviteReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsInviteSent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsKiller

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsMyPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsPlatoonInvitationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsReported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsVoiceActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsVoiceMuted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getKills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagAssist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagTooltipTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getPrestigeEmblemModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleContourUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.prestigeEmblemModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setAnonymizerTooltip

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setAvatarSessionID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsChatMuted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsCurrentPlayer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsInviteReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsInviteSent

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsKiller

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsLoaded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsMyPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsPlatoonInvitationDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsReported

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsVoiceActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsVoiceMuted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setKills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagAssist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagBlock

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagDamage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagTooltipTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleContourUrl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.BattlePlayer"
}

### gui.impl.battle.battle_page.tab_view.BattlePlayerNotFound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### gui.impl.battle.battle_page.tab_view.CommendationStateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMMENDBACK", 
    "COMMENDFIRST", 
    "MUTUALCOMMENDATION", 
    "OUTGOINGCOMMENDATION", 
    "UNAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.battle_page.tab_view.CommendationsSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CALLOUT", 
    "EARS", 
    "TAB_SCREEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.battle.battle_page.tab_view.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.CommendationsState"
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IAnonymizerController"
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IAnonymizerController"
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IAnonymizerController"
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IAnonymizerController"
}

### gui.impl.battle.battle_page.tab_view.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IAnonymizerController"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBattleSessionProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "getActiveBoosterTypes", 
    "getActiveResources", 
    "getBooster", 
    "getBoosterPriceData", 
    "getBoosters", 
    "getClanReserves", 
    "haveBooster", 
    "isBoosterHiddenInShop", 
    "personalGoodies"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBoosterPriceData

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBoosters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.haveBooster

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.isBoosterHiddenInShop

- Kind: method
- Signature: (self, boosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.personalGoodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.IBoostersStateProvider"
}

### gui.impl.battle.battle_page.tab_view.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.battle.battle_page.tab_view.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ICommendationsController"
}

### gui.impl.battle.battle_page.tab_view.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ICommendationsController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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

### gui.impl.battle.battle_page.tab_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IPlatoonController"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ISettingsCore"
}

### gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "setOnlineMode"
  ], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria.setOnlineMode

- Kind: method
- Signature: (self, onlineMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria"
}

### gui.impl.battle.battle_page.tab_view.LIVE_TAG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "NAMES", 
    "TOP_ASSIST", 
    "TOP_BLOCK", 
    "TOP_DAMAGE"
  ], 
  "bases": []
}

### gui.impl.battle.battle_page.tab_view.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor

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
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor"
}

### gui.impl.battle.battle_page.tab_view.MutedFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### gui.impl.battle.battle_page.tab_view.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.Notifiable"
}

### gui.impl.battle.battle_page.tab_view.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.Notifiable"
}

### gui.impl.battle.battle_page.tab_view.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.Notifiable"
}

### gui.impl.battle.battle_page.tab_view.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.Notifiable"
}

### gui.impl.battle.battle_page.tab_view.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.Notifiable"
}

### gui.impl.battle.battle_page.tab_view.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.impl.battle.battle_page.tab_view.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PeriodicNotifier"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.addDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getBanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getCachedItem

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanAbbrev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Kind: method
- Signature: (self, violatorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.hasDenunciationFor

- Kind: method
- Signature: (self, violatorID, topicID, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isBanned

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isChatAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isGameAdmin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setAccountAttrs

- Kind: method
- Signature: (self, accAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setBanInfo

- Kind: method
- Signature: (self, banInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setCachedItem

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setClanInfo

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.PlayerCtxStorage"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA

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

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.REQ_CRITERIA"
}

### gui.impl.battle.battle_page.tab_view.SoftException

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

### gui.impl.battle.battle_page.tab_view.TabAlias

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "RESERVES", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.battle_page.tab_view.TabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 95, 
  "attribute_names": [
    "_TabView__getBattlePlayer", 
    "_TabView__getInviteIds", 
    "_TabView__getLiveTagVehicleSets", 
    "_TabView__playerIndexes", 
    "_TabView__setBattlePlayer", 
    "_TabView__vehicleHasLiveTagValidator", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addStateForLogging", 
    "_addStats", 
    "_battleCtx", 
    "_boostersStateProvider", 
    "_canBeCommended", 
    "_fillPlayerListModel", 
    "_fillPlayerModel", 
    "_finalize", 
    "_getAnonymizerTooltipContent", 
    "_getChatUserStatuses", 
    "_getEvents", 
    "_getLiveTagTooltipContent", 
    "_getPlayerList", 
    "_getPrebattleID", 
    "_getTeam", 
    "_getVehicleInfo", 
    "_hasCurrentPlayerJustJoinedSquad", 
    "_hasMutedSelfInPlatoon", 
    "_invalidateChatActions", 
    "_invalidateCommendationState", 
    "_invalidateDenunciationInfo", 
    "_invalidateGameInfo", 
    "_invalidatePersonalInfo", 
    "_invalidatePlatoonInfo", 
    "_invalidateVehicleStats", 
    "_invalidateVehicleStatus", 
    "_invalidateVehicleTypeInfo", 
    "_invalidateVehiclesInfo", 
    "_isAlly", 
    "_isAvatarSquad", 
    "_isPlatoonInvitationEnabled", 
    "_isSquadMember", 
    "_needsResort", 
    "_notificatorManager", 
    "_onBoosterActivate", 
    "_onFogOfWarEnabled", 
    "_onLoaded", 
    "_onLoading", 
    "_onPlatoonInvite", 
    "_onPlayerCommend", 
    "_onPlayerSpeaking", 
    "_onSpottedStatusChanged", 
    "_onVOIPChannelStateToggled", 
    "_onVehicleAdded", 
    "_onVehicleUpdated", 
    "_platoonController", 
    "_resetChatActions", 
    "_resortPlayerList", 
    "_setColorblindSettings", 
    "_setCommendationSettings", 
    "_setLiveTagsSettings", 
    "_setPlatoonSettings", 
    "_settingsCore", 
    "_squadFinder", 
    "_timeTillNextPersonalReserveTick", 
    "_updateBoosters", 
    "_updateChatActions", 
    "_updateCommendationStates", 
    "_updateDenunciations", 
    "_updateInvites", 
    "_updateLiveTags", 
    "_updateSquadFinder", 
    "_updateStats", 
    "_updateStatus", 
    "_visitor", 
    "activatePersonalReserve", 
    "anonymizerController", 
    "arena", 
    "battleField", 
    "commendationsCtrl", 
    "createToolTipContent", 
    "fillViewModel", 
    "handleTabChange", 
    "modifyBattlePlayer", 
    "playerCtx", 
    "prbInvites", 
    "sessionProvider", 
    "teamInfo", 
    "usersStorage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.battle.battle_page.tab_view.TabView._TabView__getBattlePlayer

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._TabView__getInviteIds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._TabView__getLiveTagVehicleSets

- Kind: method
- Signature: (self, teamInfoLiveTagsComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._TabView__setBattlePlayer

- Kind: method
- Signature: (self, vehicleId, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._TabView__vehicleHasLiveTagValidator

- Kind: method
- Signature: (self, tagsSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._addStateForLogging

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._addStats

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._canBeCommended

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._fillPlayerListModel

- Kind: method
- Signature: (self, playerList, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._fillPlayerModel

- Kind: method
- Signature: (self, vehicleId, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getAnonymizerTooltipContent

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getChatUserStatuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getLiveTagTooltipContent

- Kind: method
- Signature: (self, player, validator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getPlayerList

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getPrebattleID

- Kind: method
- Signature: (vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getTeam

- Kind: method
- Signature: (vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._getVehicleInfo

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._hasCurrentPlayerJustJoinedSquad

- Kind: method
- Signature: (self, vehicleId, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._hasMutedSelfInPlatoon

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateChatActions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateCommendationState

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateDenunciationInfo

- Kind: method
- Signature: (self, player, violatorDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateGameInfo

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidatePersonalInfo

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidatePlatoonInfo

- Kind: method
- Signature: (self, playerModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleStats

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleStatus

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleTypeInfo

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._invalidateVehiclesInfo

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._isAlly

- Kind: method
- Signature: (self, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._isAvatarSquad

- Kind: method
- Signature: (self, prebattleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._isPlatoonInvitationEnabled

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._isSquadMember

- Kind: method
- Signature: (self, memberVehID, prebattleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._needsResort

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onBoosterActivate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onFogOfWarEnabled

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onPlatoonInvite

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onPlayerCommend

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onPlayerSpeaking

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onSpottedStatusChanged

- Kind: method
- Signature: (self, updated, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onVOIPChannelStateToggled

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onVehicleAdded

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._onVehicleUpdated

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._resetChatActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._resortPlayerList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._setColorblindSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._setCommendationSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._setLiveTagsSettings

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._setPlatoonSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._timeTillNextPersonalReserveTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateChatActions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateCommendationStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateDenunciations

- Kind: method
- Signature: (self, denunciationInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateInvites

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateLiveTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateSquadFinder

- Kind: method
- Signature: (self, vehicleId, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateStats

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView._updateStatus

- Kind: method
- Signature: (self, vehicleId, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.activatePersonalReserve

- Kind: method
- Signature: (self, boosterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.arena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.battleField

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.handleTabChange

- Kind: method
- Signature: (self, tabAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.modifyBattlePlayer

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.prbInvites

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.teamInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabView"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getPersonalReservesType", 
    "getPlayerListType", 
    "getShowCommendationAnimations", 
    "getTabSelection", 
    "personalReserves", 
    "playerList", 
    "setShowCommendationAnimations", 
    "setTabSelection"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.battle_page.tab_view.TabViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.getPersonalReservesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.getPlayerListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.getShowCommendationAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.getTabSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.personalReserves

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.playerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.setShowCommendationAnimations

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabViewModel.setTabSelection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.TabViewModel"
}

### gui.impl.battle.battle_page.tab_view.TabsAliases

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTERS", 
    "QUESTS_PROGRESS", 
    "STATS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.battle_page.tab_view.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.impl.battle.battle_page.tab_view.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.UsersStorage"
}

### gui.impl.battle.battle_page.tab_view.VEHICLE_CLASS_NAME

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

### gui.impl.battle.battle_page.tab_view.VehicleTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG", 
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "SPG", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.battle.battle_page.tab_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.battle.battle_page.tab_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewFlags"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewImpl"
}

### gui.impl.battle.battle_page.tab_view.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewModel"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### gui.impl.battle.battle_page.tab_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.battle.battle_page.tab_view.ViewSettings"
}

### gui.impl.battle.battle_page.tab_view._D_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FORBIDDEN_BY_RECEIVER", 
    "FORBIDDEN_BY_SENDER", 
    "NONE", 
    "RECEIVED_FROM", 
    "RECEIVED_INACTIVE", 
    "SENT_INACTIVE", 
    "SENT_TO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.impl.battle.battle_page.tab_view._logger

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

### gui.impl.battle.battle_page.tab_view._playerCompositionKey

- Kind: function
- Signature: (playerModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.addEventGroup

- Kind: function
- Signature: (groupArray, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.addPersonalBoostersGroup

- Kind: function
- Signature: (resourceType, boosterModelDataByType, groupArray)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.checkArenaDataProvider

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.fillPrestigeEmblemModel

- Kind: function
- Signature: (model, level, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.battle.battle_page.tab_view.generatePersonalReserveTick

- Kind: function
- Signature: (boosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.getPersonalBoosterModelDataByResourceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.getSelectedByLayout

- Kind: function
- Signature: (badgesIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.battle.battle_page.tab_view.prbInvitesProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.battle_page.tab_view.BattlePlayerNotFound — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getAnonymizerTooltip (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getAvatarSessionID (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getCommendationStateModelType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsChatMuted (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsCurrentPlayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsInviteReceived (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsInviteSent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsKiller (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsMyPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsPlatoonInvitationDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsReported (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsVoiceActive (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getIsVoiceMuted (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getKills (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagAssist (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagDamage (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagTooltipBody (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getLiveTagTooltipTitle (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getPrestigeEmblemModelType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleContourUrl (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleId (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleLevel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.getVehicleType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setAnonymizerTooltip (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setAvatarSessionID (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsChatMuted (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsCurrentPlayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsInviteReceived (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsInviteSent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsKiller (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsMyPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsPlatoonInvitationDisabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsReported (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsVoiceActive (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setIsVoiceMuted (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setKills (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagAssist (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagBlock (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagDamage (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagTooltipBody (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setLiveTagTooltipTitle (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleContourUrl (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleId (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleLevel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleName (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.BattlePlayer.setVehicleType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.BattlePlayer.commendationStateModel (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.BattlePlayer.prestigeEmblemModel (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.BattlePlayer — INHERITS → gui.impl.gen.view_models.common.user_name_model.UserNameModel (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.CommendationStateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.CommendationsSource — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.CommendationsState.canSend (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.CommendationsState.transition (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.CommendationsState.isReceived (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.CommendationsState — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.CommendationsState.isSent (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IAnonymizerController.setAnonymized (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IAnonymizerController.isAnonymized (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IAnonymizerController.isEnabled (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IAnonymizerController.isInBattle (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IAnonymizerController.isRestricted (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getActiveResources (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBooster (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBoosterPriceData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getBoosters (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.getClanReserves (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.haveBooster (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.isBoosterHiddenInShop (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.IBoostersStateProvider.personalGoodies (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.IBoostersStateProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ICommendationsController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ICommendationsController — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria.setOnlineMode (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.IgnoredFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.MutedFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.Notifiable.addNotificator (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.Notifiable.addNotificators (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.Notifiable.clearNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.Notifiable.startNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.Notifiable — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.Notifiable.stopNotification (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.PeriodicNotifier — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isBanned (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.PlayerCtxStorage — INHERITS → messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.TabAlias — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.getPersonalReservesType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.getPlayerListType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.getShowCommendationAnimations (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.getTabSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.setShowCommendationAnimations (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabViewModel.setTabSelection (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabViewModel.personalReserves (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabViewModel — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabViewModel.playerList (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._TabView__getBattlePlayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._TabView__getInviteIds (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._TabView__getLiveTagVehicleSets (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._TabView__setBattlePlayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._TabView__vehicleHasLiveTagValidator (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._addStateForLogging (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._addStats (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._canBeCommended (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._fillPlayerListModel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._fillPlayerModel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getAnonymizerTooltipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getChatUserStatuses (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getEvents (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getLiveTagTooltipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getPlayerList (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getPrebattleID (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getTeam (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._getVehicleInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._hasCurrentPlayerJustJoinedSquad (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._hasMutedSelfInPlatoon (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateChatActions (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateCommendationState (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateDenunciationInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateGameInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidatePersonalInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidatePlatoonInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleStats (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleStatus (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateVehicleTypeInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._invalidateVehiclesInfo (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._isAlly (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._isAvatarSquad (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._isPlatoonInvitationEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._isSquadMember (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._needsResort (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onBoosterActivate (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onFogOfWarEnabled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onLoaded (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onPlatoonInvite (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onPlayerCommend (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onPlayerSpeaking (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onSpottedStatusChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onVOIPChannelStateToggled (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onVehicleAdded (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._onVehicleUpdated (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._resetChatActions (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._resortPlayerList (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._setColorblindSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._setCommendationSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._setLiveTagsSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._setPlatoonSettings (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._timeTillNextPersonalReserveTick (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateBoosters (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateChatActions (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateCommendationStates (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateDenunciations (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateInvites (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateLiveTags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateSquadFinder (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateStats (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView._updateStatus (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView.activatePersonalReserve (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView.fillViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView.handleTabChange (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.TabView.modifyBattlePlayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabView.arena (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabView.battleField (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabView.prbInvites (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabView.teamInfo (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabView — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.TabView.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.TabView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.TabsAliases — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage._getCachedData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage._setCachedData (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.addUser (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.all (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getCount (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getList (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getUser (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.isClanMember (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.reduce (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.removeTags (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.removeUser (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.setUser (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.UsersStorage.switch (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.VehicleTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewFlags — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getArray (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getBool (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getMap (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getReal (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getResource (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getString (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getValue (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getView (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setArray (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setBool (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setMap (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setReal (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setResource (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setString (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setValue (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setView (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel.commit (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel.hold (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel.rollback (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewModel.transaction (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_METHOD → gui.impl.battle.battle_page.tab_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ViewSettings — DECLARES_PROPERTY → gui.impl.battle.battle_page.tab_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.battle.battle_page.tab_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view._D_STATUS — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view.prbInvitesProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.battle.battle_page.tab_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.battle.battle_page.tab_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.battle.battle_page.tab_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → VOIP (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → commendations_common.CommendationHelpers (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → gui.battle_control.arena_info.settings (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.battle.battle_page.tab_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:31Z | runtime_introspection | Read-only REPL inventory: 436 symbols and 432 relationships.
