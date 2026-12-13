# Account runtime API

- Module: Account
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:36:55Z
- Symbols: 728
- Resources: 0

## Runtime symbols

### Account

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GAMEPLAY_MASK_DEFAULT", 
    "ARENA_GUI_TYPE", 
    "Account", 
    "AccountCommands", 
    "AccountInputHandler", 
    "AccountSyncData", 
    "Achievements20", 
    "BattlePassManager", 
    "BattleResultsCache", 
    "BigWorld", 
    "Challenges", 
    "ClientBattleRoyale", 
    "ClientChat", 
    "ClientGlobalMap", 
    "ClientGoodies", 
    "ClientInvitations", 
    "ClientPrebattle", 
    "ClientUnitBrowser", 
    "ClientUnitMgr", 
    "ContactInfo", 
    "CrewAccountController", 
    "CustomFilesCache", 
    "DogTags", 
    "DossierCache", 
    "ENABLE_FREE_PREMIUM_CREW", 
    "EVENT_CLIENT_DATA", 
    "Event", 
    "FestivityManager", 
    "GameRestrictions", 
    "GiftSystem", 
    "IConnectionManager", 
    "IHangarSpace", 
    "ILobbyContext", 
    "IntUserSettings", 
    "Inventory", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MapsTraining", 
    "MessengerEntry", 
    "NotificationItem", 
    "OffersSyncData", 
    "PREBATTLE_INVITE_STATUS", 
    "PREBATTLE_TYPE", 
    "PetSystem", 
    "PlayerAccount", 
    "QUEUE_TYPE", 
    "QuestProgress", 
    "RangeStreamIDCallbacks", 
    "SPAFlags", 
    "STREAM_ID_CHAT_MAX", 
    "STREAM_ID_CHAT_MIN", 
    "SessionStatistics", 
    "Shop", 
    "SoftException", 
    "Stats", 
    "StreamData", 
    "TelecomRentals", 
    "TradeIn", 
    "Winback", 
    "_AccountRepository", 
    "_CLIENT_SERVER_VERSION", 
    "_ClientCommandProxy", 
    "_isInt", 
    "_isIntList", 
    "_isList", 
    "_isStr", 
    "_isStrList", 
    "_logger", 
    "absolute_import", 
    "chatManager", 
    "client_anonymizer", 
    "client_badges", 
    "client_blueprints", 
    "client_epic_meta_game", 
    "client_ranked", 
    "client_recycle_bin", 
    "copy", 
    "delAccountRepository", 
    "dependency", 
    "events", 
    "g_accountRepository", 
    "g_clanCache", 
    "g_offlineMapCreator", 
    "g_wgncProvider", 
    "getSchemaManager", 
    "isDeveloperFunc", 
    "logging", 
    "long", 
    "namedtuple", 
    "pickle", 
    "prbEntityProperty", 
    "readClientServerVersion", 
    "synchronizeDicts", 
    "tankmen", 
    "tokens", 
    "typing", 
    "uniprof", 
    "vehicle_rotation", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "zlib"
  ]
}

### Account.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### Account.ARENA_GAMEPLAY_MASK_DEFAULT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Account.ARENA_GUI_TYPE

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

### Account.Account

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### Account.Account._PlayerAccount__cancelCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.Account"
}

### Account.Account._subscribeForStream

- Kind: method
- Signature: (self, requestID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.Account.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account"
}

### Account.AccountInputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "handleAxisEvent", 
    "handleKeyEvent", 
    "handleMouseEvent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.AccountInputHandler.handleAxisEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.AccountInputHandler"
}

### Account.AccountInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.AccountInputHandler"
}

### Account.AccountInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.AccountInputHandler"
}

### Account.Achievements20

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Achievements20__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setAchievementsLayout", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.Achievements20._Achievements20__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.setAchievementsLayout

- Kind: method
- Signature: (self, layout, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.Achievements20.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20"
}

### Account.BattlePassManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BattlePassManager__onGetCacheResponse", 
    "activateChapter", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.BattlePassManager._BattlePassManager__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.BattlePassManager.activateChapter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.BattlePassManager.getCache

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.BattlePassManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.BattlePassManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.BattlePassManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager"
}

### Account.Challenges

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_Challenges__onGetCacheResponse", 
    "activateChallenge", 
    "completeActiveChallenge", 
    "completeActiveQuest", 
    "failActiveQuest", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetChallengeProgress", 
    "restartChallenge", 
    "setActiveChallengeAttempts", 
    "setChallengeCompletions", 
    "setChallengeRestartsUsed", 
    "surrenderChallenge", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.Challenges._Challenges__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.activateChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.completeActiveChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.completeActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.failActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.resetChallengeProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.restartChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.setActiveChallengeAttempts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.setChallengeCompletions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.setChallengeRestartsUsed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.surrenderChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.Challenges.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges"
}

### Account.ClientChat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_ClientChat__actionHandlers", 
    "_ClientChat__baseChannelChatCommand", 
    "_ClientChat__baseChatCommand", 
    "_ClientChat__baseInviteCommand", 
    "_ClientChat__dataProcessors", 
    "_ClientChat__dataTimeProcessor", 
    "_ClientChat__getChatActionCallbacks", 
    "_ClientChat__inviteDataTimeProcessor", 
    "_ClientChat__onReceiveInvite", 
    "_ClientChat__receiveStreamedData", 
    "_ClientChat__systemMessageTimeProcessor", 
    "_processChatError", 
    "acceptPrebattleInvite", 
    "acquireRequestID", 
    "addFriend", 
    "addIgnored", 
    "broadcast", 
    "createBarterInvite", 
    "createChatChannel", 
    "createPrebattleInvite", 
    "createPrivate", 
    "destroyChatChannel", 
    "enterChat", 
    "findChatChannels", 
    "findUsers", 
    "getActiveInvites", 
    "getArchiveInvites", 
    "getChannelInfoById", 
    "leaveChat", 
    "logVivoxLogin", 
    "onChatAction", 
    "onChatActionFailure", 
    "rejectInvite", 
    "removeFriend", 
    "removeIgnored", 
    "requestChatChannelMembers", 
    "requestChatChannelMembersCount", 
    "requestFriendStatus", 
    "requestLastSysMessages", 
    "requestSystemChatChannels", 
    "requestUsersRoster", 
    "requestVOIPCredentials", 
    "sendChannelChatCommand", 
    "setChatActionsCallbacks", 
    "subscribeChatAction", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.ClientChat._ClientChat__baseChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__baseChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__baseInviteCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__dataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__inviteDataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__onReceiveInvite

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__receiveStreamedData

- Kind: method
- Signature: (self, streamID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._ClientChat__systemMessageTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat._processChatError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.acceptPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.acquireRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.addFriend

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.addIgnored

- Kind: method
- Signature: (self, ignoredID, ignoredName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.broadcast

- Kind: method
- Signature: (self, channelId, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.createBarterInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.createChatChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.createPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.createPrivate

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.destroyChatChannel

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.enterChat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.findChatChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.getActiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.getArchiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.getChannelInfoById

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.leaveChat

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.onChatAction

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.onChatActionFailure

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.rejectInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.removeFriend

- Kind: method
- Signature: (self, friendID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.removeIgnored

- Kind: method
- Signature: (self, ignoredID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestChatChannelMembers

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestChatChannelMembersCount

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestFriendStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestLastSysMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestSystemChatChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestUsersRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.requestVOIPCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.sendChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.setChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientChat.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat"
}

### Account.ClientGlobalMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientGlobalMap__callGlobalMapMethod", 
    "_ClientGlobalMap__getNextRequestID", 
    "_removeBattle", 
    "_removeBattleUnit", 
    "_unpackBattle", 
    "_unpackBattleUnit", 
    "clear", 
    "joinBattle", 
    "keepAlive", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "setAccount", 
    "setDevMode", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "GlobalMapBase.GlobalMapBase"
  ]
}

### Account.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap._ClientGlobalMap__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.joinBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.keepAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.onGlobalMapReply

- Kind: method
- Signature: (self, reqID, resultCode, resultString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.onGlobalMapUpdate

- Kind: method
- Signature: (self, packedOps, packedUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.setDevMode

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientGlobalMap.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap"
}

### Account.ClientUnitBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "clear", 
    "left", 
    "onError", 
    "onResultsSet", 
    "onResultsUpdate", 
    "recenter", 
    "refresh", 
    "right", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.ClientUnitBrowser.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.left

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.onError

- Kind: method
- Signature: (self, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.onResultsSet

- Kind: method
- Signature: (self, pickledBrowserResultsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.onResultsUpdate

- Kind: method
- Signature: (self, pickledBrowserUpdatesDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.recenter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.right

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitBrowser.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser"
}

### Account.ClientUnitMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ClientUnitMgr__getNextRequestID", 
    "_callAPI", 
    "_clearUnit", 
    "_doUnitCmd", 
    "_restore", 
    "clear", 
    "doCustomUnitCmd", 
    "invite", 
    "join", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "setAllRosterSlots", 
    "unit"
  ], 
  "bases": [
    "AccountUnitAPI.UnitClientAPI"
  ]
}

### Account.ClientUnitMgr._ClientUnitMgr__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr._clearUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr._restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.doCustomUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.onUnitError

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.onUnitNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.onUnitUpdate

- Kind: method
- Signature: (self, unitMgrID, packedUnit, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.setAllRosterSlots

- Kind: method
- Signature: (self, rosterDefsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ClientUnitMgr.unit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.ClientUnitMgr"
}

### Account.ContactInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "KEY_EMAIL", 
    "KEY_HOST", 
    "KEY_PASSWORD", 
    "KEY_REMEMBER", 
    "KEY_USER", 
    "_ContactInfo__checkLoginDataSection", 
    "getLoginDataSection", 
    "readLocalLoginData", 
    "writeLocalLoginData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.ContactInfo._ContactInfo__checkLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo"
}

### Account.ContactInfo.getLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo"
}

### Account.ContactInfo.readLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo"
}

### Account.ContactInfo.writeLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo"
}

### Account.DogTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_DogTags__handleResetNotifications", 
    "_DogTags__handleSynchNotifications", 
    "_DogTags__onGetCacheResponse", 
    "_DogTags__onUpdatePlayerDTCmdResponseReceived", 
    "_makeDisplayableDT", 
    "equipDT", 
    "getCache", 
    "getComponentProgress", 
    "getDisplayableDT", 
    "getDisplayableDTForComponents", 
    "getDogTagComponentForAccount", 
    "getSkillData", 
    "getUnlockedComps", 
    "getUnseenComps", 
    "getUnseenCoupledComps", 
    "getUnseenCustomizableComps", 
    "isSynchronized", 
    "lockComponentsDev", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "setProgressDev", 
    "synchronize", 
    "unlockAllComponentsDev", 
    "unlockComponentsDev", 
    "updatePlayerDT", 
    "updateSetting", 
    "updateSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.DogTags._DogTags__handleResetNotifications

- Kind: method
- Signature: (self, resetData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags._DogTags__handleSynchNotifications

- Kind: method
- Signature: (self, dogTagsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags._DogTags__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags._makeDisplayableDT

- Kind: method
- Signature: (clanProfile, playerDT)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.equipDT

- Kind: method
- Signature: (background, engraving)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getComponentProgress

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getDisplayableDT

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getDisplayableDTForComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getDogTagComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnlockedComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenCoupledComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.getUnseenCustomizableComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.lockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.setProgressDev

- Kind: method
- Signature: (self, compId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.unlockAllComponentsDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.unlockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.updatePlayerDT

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.updateSetting

- Kind: method
- Signature: (self, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.DogTags.updateSettings

- Kind: method
- Signature: (self, showVictimsDogTag, showDogTagToKiller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags"
}

### Account.ENABLE_FREE_PREMIUM_CREW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### Account.EVENT_CLIENT_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

### Account.EVENT_CLIENT_DATA.REVISION

- Kind: method
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.EVENT_CLIENT_DATA"
}

### Account.FestivityManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_FestivityManager__onGetCacheResponse", 
    "_FestivityManager__onGetResponse", 
    "_festivityFactory", 
    "get", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.FestivityManager._FestivityManager__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager._FestivityManager__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.FestivityManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager"
}

### Account.GameRestrictions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_GameRestrictions__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.GameRestrictions._GameRestrictions__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions"
}

### Account.GameRestrictions.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions"
}

### Account.GameRestrictions.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions"
}

### Account.GameRestrictions.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions"
}

### Account.GameRestrictions.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions"
}

### Account.GiftSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_GiftSystem__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "requestGiftsHistory", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.GiftSystem._GiftSystem__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.GiftSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.GiftSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.GiftSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.GiftSystem.requestGiftsHistory

- Kind: method
- Signature: (self, reqEventIds, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.GiftSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem"
}

### Account.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager"
}

### Account.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IConnectionManager"
}

### Account.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.IHangarSpace"
}

### Account.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### Account.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext"
}

### Account.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.MapsTraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MapsTraining__getResult", 
    "_MapsTraining__onGetCacheResponse", 
    "getCache", 
    "getGeometryData", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.MapsTraining._MapsTraining__getResult

- Kind: method
- Signature: (self, progress, vehType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining._MapsTraining__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.getGeometryData

- Kind: method
- Signature: (self, geometryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.MapsTraining.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining"
}

### Account.NotificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_NotificationItem__compare"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.NotificationItem._NotificationItem__compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.NotificationItem"
}

### Account.OffersSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_synchronize"
  ], 
  "bases": [
    "account_helpers.AccountSyncData.BaseSyncDataCache"
  ]
}

### Account.OffersSyncData._synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.OffersSyncData"
}

### Account.PREBATTLE_INVITE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LEGIONARIES_NOT_ALLOWED", 
    "OK", 
    "WRONG_CLAN"
  ], 
  "bases": []
}

### Account.PREBATTLE_TYPE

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

### Account.PetSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PetSystem__onGetCacheResponse", 
    "activateEventDev", 
    "addFirstClickSynergy", 
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "getCache", 
    "interactWithEvent", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "selectActiveBonus", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.PetSystem._PetSystem__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.activateEventDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.addFirstClickSynergy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.addPetDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.buyPet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.interactWithEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.selectActiveBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.selectActivePet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.selectPetName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.selectPetStateBehavior

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PetSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem"
}

### Account.PlayerAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 173, 
  "attribute_names": [
    "_PlayerAccount__cancelCommands", 
    "_PlayerAccount__doCmd", 
    "_PlayerAccount__getRequestID", 
    "_PlayerAccount__onStreamCompletePredef", 
    "_doCmdInt", 
    "_doCmdInt2", 
    "_doCmdInt2Str", 
    "_doCmdInt3", 
    "_doCmdInt3Str", 
    "_doCmdInt4", 
    "_doCmdIntArr", 
    "_doCmdIntArrStrArr", 
    "_doCmdIntStr", 
    "_doCmdIntStrArr", 
    "_doCmdNoArgs", 
    "_doCmdStr", 
    "_doCmdStrArr", 
    "_initTimeCorrection", 
    "_prbEntity", 
    "_subscribeForStream", 
    "_synchronizeCacheDict", 
    "_synchronizeCacheSimpleValue", 
    "_synchronizeDisabledPersonalMissions", 
    "_synchronizeEventNotifications", 
    "_synchronizeServerSettings", 
    "_update", 
    "activateClanBooster", 
    "activateGoodie", 
    "activatePersonalMissionsSeason", 
    "addBlueprintFragment", 
    "addCrewBooks", 
    "addEquipment", 
    "banUnbanUser", 
    "changeEventEnqueueData", 
    "connectionMgr", 
    "createArenaFromQueue", 
    "deactivateClanBoosters", 
    "dequeueEventBattles", 
    "dequeueMapbox", 
    "dequeueMapsTraininig", 
    "dequeueRandom", 
    "dequeueRanked", 
    "dequeueWinback", 
    "dismountEnhancement", 
    "doActions", 
    "enqueueEventBattles", 
    "enqueueMapbox", 
    "enqueueMapsTraininig", 
    "enqueueRandom", 
    "enqueueRanked", 
    "enqueueWinback", 
    "exchangeBlueprintsSale", 
    "flushArenaRelations", 
    "getPersonalMissionReward", 
    "getPersonalMissionsQuestRewards", 
    "getServerSettings", 
    "getUnpackedEventsData", 
    "handleKeyEvent", 
    "hangarSpace", 
    "isInBattleQueue", 
    "lobbyContext", 
    "logUXEvents", 
    "logXMPPEvents", 
    "makeDenunciation", 
    "messenger_onActionByServer_chat2", 
    "objectsSelectionEnabled", 
    "onArenaCreated", 
    "onArenaJoinFailure", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCenterIsLongDisconnected", 
    "onClanInfoReceived", 
    "onCmdResponse", 
    "onCmdResponseExt", 
    "onDequeued", 
    "onEnqueueFailure", 
    "onEnqueued", 
    "onGlobalMapReply", 
    "onGlobalMapUpdate", 
    "onIGRTypeChanged", 
    "onKickedFromArena", 
    "onKickedFromPrebattle", 
    "onKickedFromQueue", 
    "onKickedFromServer", 
    "onPrebattleJoinFailure", 
    "onPrebattleJoined", 
    "onPrebattleLeft", 
    "onSendPrebattleInvites", 
    "onStreamComplete", 
    "onTokenReceived", 
    "onUnitBrowserError", 
    "onUnitBrowserResultsSet", 
    "onUnitBrowserResultsUpdate", 
    "onUnitCallOk", 
    "onUnitError", 
    "onUnitNotify", 
    "onUnitUpdate", 
    "pausePersonalMissions", 
    "pawnFreeAwardList", 
    "prb_acceptInvite", 
    "prb_assign", 
    "prb_assignGroup", 
    "prb_changeArena", 
    "prb_changeArenaVoip", 
    "prb_changeComment", 
    "prb_changeGameplaysMask", 
    "prb_changeOpenStatus", 
    "prb_changeRoundLength", 
    "prb_createDev", 
    "prb_createTraining", 
    "prb_declineInvite", 
    "prb_join", 
    "prb_kick", 
    "prb_leave", 
    "prb_notReady", 
    "prb_ready", 
    "prb_sendInvites", 
    "prb_swapGroupsWithinTeam", 
    "prb_swapTeams", 
    "prb_swapTeamsWithinGroup", 
    "prb_teamNotReady", 
    "prb_teamReady", 
    "processInvitations", 
    "receiveActiveArenas", 
    "receiveConversionResults", 
    "receiveMultipleOfferGifts", 
    "receiveNotification", 
    "receiveOfferGift", 
    "receivePrebattleRoster", 
    "receivePrebattles", 
    "receiveQueueInfo", 
    "receiveServerStats", 
    "registerWithPlayerSatisfactionMgr", 
    "reloadShop", 
    "removeEquipment", 
    "removeGoodie", 
    "requestAccountDossier", 
    "requestMapsTrainingInitialConfiguration", 
    "requestPlayerClanInfo", 
    "requestPlayerGlobalRating", 
    "requestPlayerInfo", 
    "requestPlayersGlobalRating", 
    "requestPrebattleRoster", 
    "requestPrebattles", 
    "requestPrebattlesByName", 
    "requestQueueInfo", 
    "requestServerStats", 
    "requestSingleToken", 
    "requestToken", 
    "requestVehicleDossier", 
    "requestWGMBalanceInfo", 
    "resetPersonalMissions", 
    "resyncDossiers", 
    "runQuest", 
    "selectPersonalMissions", 
    "sendNotificationReply", 
    "setEnhancement", 
    "setLanguage", 
    "setOfferBannerSeen", 
    "setServiceRecordCustomizations", 
    "showGUI", 
    "startWatchingReplay", 
    "submitPlayerSatisfactionRating", 
    "targetBlur", 
    "targetFocus", 
    "unlockPostProgressionTree", 
    "update", 
    "updatePrebattle", 
    "verifyFinPassword"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "ClientChat.ClientChat"
  ]
}

### Account.PlayerAccount._PlayerAccount__cancelCommands

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._subscribeForStream

- Kind: method
- Signature: (self, requestID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.PlayerAccount.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount"
}

### Account.QUEUE_TYPE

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

### Account.RangeStreamIDCallbacks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_RangeStreamIDCallbacks__getKeySequence", 
    "addRangeCallback", 
    "clear", 
    "delRangeCallback", 
    "getCallbackForStreamID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks"
}

### Account.RangeStreamIDCallbacks.addRangeCallback

- Kind: method
- Signature: (self, range, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks"
}

### Account.RangeStreamIDCallbacks.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks"
}

### Account.RangeStreamIDCallbacks.delRangeCallback

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks"
}

### Account.RangeStreamIDCallbacks.getCallbackForStreamID

- Kind: method
- Signature: (self, streamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks"
}

### Account.SPAFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCountry", 
    "getFlag", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.SPAFlags.getCountry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.getFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.SPAFlags.synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags"
}

### Account.STREAM_ID_CHAT_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Account.STREAM_ID_CHAT_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Account.SessionStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_SessionStatistics__onGetCacheResponse", 
    "getCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetStats", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.SessionStatistics._SessionStatistics__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.resetStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SessionStatistics.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics"
}

### Account.SoftException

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

### Account.StreamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StreamData(data, isCorrupted, origPacketLen, packetLen, origCrc32, crc32)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "crc32", 
    "data", 
    "isCorrupted", 
    "origCrc32", 
    "origPacketLen", 
    "packetLen"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### Account.StreamData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.StreamData"
}

### Account.StreamData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StreamData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Account.StreamData"
}

### Account.StreamData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StreamData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Account.StreamData"
}

### Account.StreamData.crc32

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.StreamData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.StreamData.isCorrupted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.StreamData.origCrc32

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.StreamData.origPacketLen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.StreamData.packetLen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account.StreamData"
}

### Account.TelecomRentals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_lobbyContext", 
    "_onCmdResponseReceived", 
    "getAvailableRentCount", 
    "getRentsPending", 
    "getRosterExpirationTime", 
    "getTotalRentCount", 
    "hasPartnership", 
    "isActive", 
    "isBlocked", 
    "itemsCache", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "resetRentsPending", 
    "setAccount", 
    "setRentPending", 
    "setRentalTokensDev", 
    "simulateRentTank", 
    "synchronize", 
    "togglePartnership"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.TelecomRentals._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getAvailableRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getRentsPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getRosterExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.getTotalRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.hasPartnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.resetRentsPending

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.setRentalTokensDev

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.simulateRentTank

- Kind: method
- Signature: (self, tankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TelecomRentals.togglePartnership

- Kind: method
- Signature: (self, partnershipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals"
}

### Account.TradeIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_onCmdResponseReceived", 
    "addTokenDev", 
    "removeTokenDev", 
    "setAccount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.TradeIn._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn"
}

### Account.TradeIn.addTokenDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn"
}

### Account.TradeIn.removeTokenDev

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn"
}

### Account.TradeIn.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn"
}

### Account.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "turnOffBattles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.Winback.turnOffBattles

- Kind: method
- Signature: (self, reason, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Winback"
}

### Account._AccountRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fileServerSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account._AccountRepository.fileServerSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Account._AccountRepository"
}

### Account._ClientCommandProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_COMMAND_SIGNATURES", 
    "perform", 
    "setGateway"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account._ClientCommandProxy.perform

- Kind: method
- Signature: (self, commandName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account._ClientCommandProxy"
}

### Account._ClientCommandProxy.setGateway

- Kind: method
- Signature: (self, commandGateway)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account._ClientCommandProxy"
}

### Account._isInt

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account._isIntList

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account._isList

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account._isStr

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account._isStrList

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### Account.chatManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "battleCommonChannelID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "playerProxy", 
      "type": "Account.PlayerAccount"
    }, 
    {
      "name": "_ChatManager__chatActionCallbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "battleTeamChannelID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ChatManager.ChatManager"
}

### Account.delAccountRepository

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.events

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

### Account.g_accountRepository

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    {
      "name": "shop", 
      "type": "account_helpers.Shop.Shop"
    }, 
    {
      "name": "eventsData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "goodies", 
      "type": "account_helpers.ClientGoodies.ClientGoodies"
    }, 
    {
      "name": "tradeIn", 
      "type": "account_helpers.trade_in.TradeIn"
    }, 
    {
      "name": "vehicleRotation", 
      "type": "account_helpers.vehicle_rotation.VehicleRotation"
    }, 
    {
      "name": "challenges", 
      "type": "account_helpers.challenges.Challenges"
    }, 
    {
      "name": "battlePass", 
      "type": "account_helpers.battle_pass.BattlePassManager"
    }, 
    {
      "name": "requestID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "renewableSubscription", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "contactInfo", 
      "type": "ContactInfo.ContactInfo"
    }, 
    {
      "name": "badges", 
      "type": "account_helpers.client_badges.ClientBadges"
    }, 
    {
      "name": "className", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "questProgress", 
      "type": "account_helpers.QuestProgress.QuestProgress"
    }, 
    {
      "name": "dossierCache", 
      "type": "account_helpers.DossierCache.DossierCache"
    }, 
    {
      "name": "stats", 
      "type": "account_helpers.Stats.Stats"
    }, 
    {
      "name": "gameRestrictions", 
      "type": "account_helpers.game_restrictions.GameRestrictions"
    }, 
    {
      "name": "petSystem", 
      "type": "account_helpers.pet_system.PetSystem"
    }, 
    {
      "name": "serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "offers", 
      "type": "account_helpers.offers.sync_data.OffersSyncData"
    }, 
    {
      "name": "inventory", 
      "type": "account_helpers.Inventory.Inventory"
    }, 
    {
      "name": "dogTags", 
      "type": "account_helpers.dog_tags.DogTags"
    }, 
    {
      "name": "winback", 
      "type": "account_helpers.winback.Winback"
    }, 
    {
      "name": "commandProxy", 
      "type": "Account._ClientCommandProxy"
    }, 
    {
      "name": "achievements20", 
      "type": "account_helpers.achievements20.Achievements20"
    }, 
    {
      "name": "prebattleAutoInvites", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "prebattleInvites", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "prebattleInvitations", 
      "type": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
    }, 
    {
      "name": "intUserSettings", 
      "type": "account_helpers.settings_core.IntUserSettings.IntUserSettings"
    }, 
    {
      "name": "spaFlags", 
      "type": "account_helpers.spa_flags.SPAFlags"
    }, 
    {
      "name": "crewAccountController", 
      "type": "account_helpers.CrewAccountController.CrewAccountController"
    }, 
    {
      "name": "customFilesCache", 
      "type": "account_helpers.CustomFilesCache.CustomFilesCache"
    }, 
    {
      "name": "ranked", 
      "type": "account_helpers.client_ranked.ClientRanked"
    }, 
    {
      "name": "blueprints", 
      "type": "account_helpers.client_blueprints.ClientBlueprints"
    }, 
    {
      "name": "recycleBin", 
      "type": "account_helpers.client_recycle_bin.ClientRecycleBin"
    }, 
    {
      "name": "epicMetaGame", 
      "type": "account_helpers.client_epic_meta_game.ClientEpicMetaGame"
    }, 
    {
      "name": "anonymizer", 
      "type": "account_helpers.client_anonymizer.ClientAnonymizer"
    }, 
    {
      "name": "telecomRentals", 
      "type": "account_helpers.telecom_rentals.TelecomRentals"
    }, 
    {
      "name": "personalMissionsLock", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "eventNotifications", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "mapsTraining", 
      "type": "account_helpers.maps_training.MapsTraining"
    }, 
    {
      "name": "syncData", 
      "type": "account_helpers.AccountSyncData.AccountSyncData"
    }, 
    {
      "name": "giftSystem", 
      "type": "account_helpers.gift_system.GiftSystem"
    }, 
    {
      "name": "battleResultsCache", 
      "type": "shared_utils.account_helpers.BattleResultsCache.BattleResultsCache"
    }, 
    {
      "name": "gMap", 
      "type": "__builtin__.instance"
    }, 
    {
      "name": "battleRoyale", 
      "type": "account_helpers.ClientBattleRoyale.ClientBattleRoyale"
    }, 
    {
      "name": "festivities", 
      "type": "account_helpers.festivity_manager.FestivityManager"
    }, 
    {
      "name": "weeklyQuests", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "freePremiumCrew", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "clanMembers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "platformBlueprintsConvertSaleLimits", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "dailyQuests", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "Account._AccountRepository"
}

### Account.g_clanCache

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
      "type": "__builtin__.unicode"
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
      "type": "__builtin__.unicode"
    }, 
    {
      "name": "_ClanCache__clanMembersLen", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.clans.clan_cache._ClanCache"
}

### Account.g_offlineMapCreator

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "_OfflineMapCreator__isActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_OfflineMapCreator__destroyFunc", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__arenaTypeID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_OfflineMapCreator__space", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__vEntityId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__cam", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__loadingStatus", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OfflineMapCreator__spaceMappingId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_OfflineMapCreator__waitCallback", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "OfflineMapCreator.OfflineMapCreator"
}

### Account.getSchemaManager

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.isDeveloperFunc

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Account.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.prbEntityProperty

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

### Account.readClientServerVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Account.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- Account.AccountInputHandler — DECLARES_METHOD → Account.AccountInputHandler.handleAxisEvent (Runtime class dictionary)
- Account.AccountInputHandler — DECLARES_METHOD → Account.AccountInputHandler.handleKeyEvent (Runtime class dictionary)
- Account.AccountInputHandler — DECLARES_METHOD → Account.AccountInputHandler.handleMouseEvent (Runtime class dictionary)
- Account.AccountInputHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.Account — DECLARES_METHOD → Account.Account._PlayerAccount__cancelCommands (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._PlayerAccount__doCmd (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._PlayerAccount__getRequestID (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt2 (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt2Str (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt3 (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt3Str (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdInt4 (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdIntArr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdIntArrStrArr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdIntStr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdIntStrArr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdNoArgs (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdStr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._doCmdStrArr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._initTimeCorrection (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._subscribeForStream (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._synchronizeCacheDict (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._synchronizeCacheSimpleValue (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._synchronizeEventNotifications (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._synchronizeServerSettings (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account._update (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.activateClanBooster (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.activateGoodie (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.activatePersonalMissionsSeason (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.addBlueprintFragment (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.addCrewBooks (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.addEquipment (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.banUnbanUser (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.changeEventEnqueueData (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.createArenaFromQueue (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.deactivateClanBoosters (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueEventBattles (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueMapbox (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueMapsTraininig (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueRandom (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueRanked (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dequeueWinback (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.dismountEnhancement (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.doActions (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueEventBattles (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueMapbox (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueMapsTraininig (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueRandom (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueRanked (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.enqueueWinback (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.exchangeBlueprintsSale (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.flushArenaRelations (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.getPersonalMissionReward (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.getPersonalMissionsQuestRewards (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.getServerSettings (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.getUnpackedEventsData (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.handleKeyEvent (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.isInBattleQueue (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.logUXEvents (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.logXMPPEvents (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.makeDenunciation (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.objectsSelectionEnabled (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onArenaCreated (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onArenaJoinFailure (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onBecomeNonPlayer (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onBecomePlayer (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onCenterIsLongDisconnected (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onClanInfoReceived (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onCmdResponse (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onCmdResponseExt (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onDequeued (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onEnqueueFailure (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onEnqueued (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onGlobalMapReply (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onGlobalMapUpdate (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onIGRTypeChanged (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onKickedFromArena (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onKickedFromPrebattle (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onKickedFromQueue (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onKickedFromServer (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onPrebattleJoinFailure (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onPrebattleJoined (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onPrebattleLeft (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onSendPrebattleInvites (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onStreamComplete (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onTokenReceived (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitBrowserError (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitBrowserResultsSet (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitBrowserResultsUpdate (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitCallOk (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitError (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitNotify (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.onUnitUpdate (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.pausePersonalMissions (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.pawnFreeAwardList (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_acceptInvite (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_assign (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_assignGroup (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeArena (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeArenaVoip (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeComment (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeGameplaysMask (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeOpenStatus (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_changeRoundLength (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_createDev (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_createTraining (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_declineInvite (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_join (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_kick (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_leave (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_notReady (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_ready (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_sendInvites (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_swapGroupsWithinTeam (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_swapTeams (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_swapTeamsWithinGroup (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_teamNotReady (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.prb_teamReady (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.processInvitations (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveActiveArenas (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveConversionResults (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveMultipleOfferGifts (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveNotification (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveOfferGift (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receivePrebattleRoster (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receivePrebattles (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveQueueInfo (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.receiveServerStats (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.reloadShop (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.removeEquipment (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.removeGoodie (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestAccountDossier (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPlayerClanInfo (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPlayerGlobalRating (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPlayerInfo (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPlayersGlobalRating (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPrebattleRoster (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPrebattles (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestPrebattlesByName (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestQueueInfo (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestServerStats (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestSingleToken (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestToken (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestVehicleDossier (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.requestWGMBalanceInfo (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.resetPersonalMissions (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.resyncDossiers (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.runQuest (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.selectPersonalMissions (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.sendNotificationReply (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.setEnhancement (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.setLanguage (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.setOfferBannerSeen (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.setServiceRecordCustomizations (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.showGUI (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.startWatchingReplay (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.submitPlayerSatisfactionRating (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.targetBlur (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.targetFocus (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.unlockPostProgressionTree (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.update (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.updatePrebattle (Runtime class dictionary)
- Account.Account — DECLARES_METHOD → Account.Account.verifyFinPassword (Runtime class dictionary)
- Account.Account — DECLARES_PROPERTY → Account.Account._prbEntity (Runtime property descriptor)
- Account.Account — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Account.Account — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20._Achievements20__onGetCacheResponse (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.getCache (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.onAccountBecomePlayer (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.setAccount (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.setAchievementsLayout (Runtime class dictionary)
- Account.Achievements20 — DECLARES_METHOD → Account.Achievements20.synchronize (Runtime class dictionary)
- Account.Achievements20 — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager._BattlePassManager__onGetCacheResponse (Runtime class dictionary)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager.activateChapter (Runtime class dictionary)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager.getCache (Runtime class dictionary)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager.onAccountBecomePlayer (Runtime class dictionary)
- Account.BattlePassManager — DECLARES_METHOD → Account.BattlePassManager.synchronize (Runtime class dictionary)
- Account.BattlePassManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.Challenges — DECLARES_METHOD → Account.Challenges._Challenges__onGetCacheResponse (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.activateChallenge (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.completeActiveChallenge (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.completeActiveQuest (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.failActiveQuest (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.getCache (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.onAccountBecomePlayer (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.resetChallengeProgress (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.restartChallenge (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.setActiveChallengeAttempts (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.setChallengeCompletions (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.setChallengeRestartsUsed (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.surrenderChallenge (Runtime class dictionary)
- Account.Challenges — DECLARES_METHOD → Account.Challenges.synchronize (Runtime class dictionary)
- Account.Challenges — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__baseChannelChatCommand (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__baseChatCommand (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__baseInviteCommand (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__dataTimeProcessor (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__getChatActionCallbacks (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__inviteDataTimeProcessor (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__onReceiveInvite (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__receiveStreamedData (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._ClientChat__systemMessageTimeProcessor (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat._processChatError (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.acceptPrebattleInvite (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.acquireRequestID (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.addFriend (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.addIgnored (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.broadcast (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.createBarterInvite (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.createChatChannel (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.createPrebattleInvite (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.createPrivate (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.destroyChatChannel (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.enterChat (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.findChatChannels (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.findUsers (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.getActiveInvites (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.getArchiveInvites (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.getChannelInfoById (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.leaveChat (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.logVivoxLogin (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.onChatAction (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.onChatActionFailure (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.rejectInvite (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.removeFriend (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.removeIgnored (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestChatChannelMembers (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestChatChannelMembersCount (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestFriendStatus (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestLastSysMessages (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestSystemChatChannels (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestUsersRoster (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.requestVOIPCredentials (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.sendChannelChatCommand (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.setChatActionsCallbacks (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.subscribeChatAction (Runtime class dictionary)
- Account.ClientChat — DECLARES_METHOD → Account.ClientChat.unsubscribeChatAction (Runtime class dictionary)
- Account.ClientChat — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._ClientGlobalMap__callGlobalMapMethod (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._ClientGlobalMap__getNextRequestID (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._removeBattle (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._removeBattleUnit (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._unpackBattle (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap._unpackBattleUnit (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.clear (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.joinBattle (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.keepAlive (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.onGlobalMapReply (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.onGlobalMapUpdate (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.setAccount (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.setDevMode (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.subscribe (Runtime class dictionary)
- Account.ClientGlobalMap — DECLARES_METHOD → Account.ClientGlobalMap.unsubscribe (Runtime class dictionary)
- Account.ClientGlobalMap — INHERITS → GlobalMapBase.GlobalMapBase (Runtime class __bases__)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.clear (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.left (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.onError (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.onResultsSet (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.onResultsUpdate (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.recenter (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.refresh (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.right (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.subscribe (Runtime class dictionary)
- Account.ClientUnitBrowser — DECLARES_METHOD → Account.ClientUnitBrowser.unsubscribe (Runtime class dictionary)
- Account.ClientUnitBrowser — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr._ClientUnitMgr__getNextRequestID (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr._callAPI (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr._clearUnit (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr._doUnitCmd (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr._restore (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.clear (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.doCustomUnitCmd (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.invite (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.join (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.onUnitCallOk (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.onUnitError (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.onUnitNotify (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.onUnitUpdate (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_METHOD → Account.ClientUnitMgr.setAllRosterSlots (Runtime class dictionary)
- Account.ClientUnitMgr — DECLARES_PROPERTY → Account.ClientUnitMgr.unit (Runtime property descriptor)
- Account.ClientUnitMgr — INHERITS → AccountUnitAPI.UnitClientAPI (Runtime class __bases__)
- Account.ContactInfo — DECLARES_METHOD → Account.ContactInfo._ContactInfo__checkLoginDataSection (Runtime class dictionary)
- Account.ContactInfo — DECLARES_METHOD → Account.ContactInfo.getLoginDataSection (Runtime class dictionary)
- Account.ContactInfo — DECLARES_METHOD → Account.ContactInfo.readLocalLoginData (Runtime class dictionary)
- Account.ContactInfo — DECLARES_METHOD → Account.ContactInfo.writeLocalLoginData (Runtime class dictionary)
- Account.ContactInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.DogTags — DECLARES_METHOD → Account.DogTags._DogTags__handleResetNotifications (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags._DogTags__handleSynchNotifications (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags._DogTags__onGetCacheResponse (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags._makeDisplayableDT (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.equipDT (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getCache (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getComponentProgress (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getDisplayableDT (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getDisplayableDTForComponents (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getDogTagComponentForAccount (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getSkillData (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getUnlockedComps (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getUnseenComps (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getUnseenCoupledComps (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.getUnseenCustomizableComps (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.isSynchronized (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.lockComponentsDev (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.onAccountBecomePlayer (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.setAccount (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.setProgressDev (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.synchronize (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.unlockAllComponentsDev (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.unlockComponentsDev (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.updatePlayerDT (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.updateSetting (Runtime class dictionary)
- Account.DogTags — DECLARES_METHOD → Account.DogTags.updateSettings (Runtime class dictionary)
- Account.DogTags — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.EVENT_CLIENT_DATA — DECLARES_METHOD → Account.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager._FestivityManager__onGetCacheResponse (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager._FestivityManager__onGetResponse (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager.get (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager.getCache (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager.onAccountBecomePlayer (Runtime class dictionary)
- Account.FestivityManager — DECLARES_METHOD → Account.FestivityManager.synchronize (Runtime class dictionary)
- Account.FestivityManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.GameRestrictions — DECLARES_METHOD → Account.GameRestrictions._GameRestrictions__onGetCacheResponse (Runtime class dictionary)
- Account.GameRestrictions — DECLARES_METHOD → Account.GameRestrictions.getCache (Runtime class dictionary)
- Account.GameRestrictions — DECLARES_METHOD → Account.GameRestrictions.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.GameRestrictions — DECLARES_METHOD → Account.GameRestrictions.onAccountBecomePlayer (Runtime class dictionary)
- Account.GameRestrictions — DECLARES_METHOD → Account.GameRestrictions.synchronize (Runtime class dictionary)
- Account.GameRestrictions — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem._GiftSystem__onGetCacheResponse (Runtime class dictionary)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem.getCache (Runtime class dictionary)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem.onAccountBecomePlayer (Runtime class dictionary)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem.requestGiftsHistory (Runtime class dictionary)
- Account.GiftSystem — DECLARES_METHOD → Account.GiftSystem.synchronize (Runtime class dictionary)
- Account.GiftSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.disconnect (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.initiateConnection (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.isConnected (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.isDisconnected (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.isStandalone (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.setLastLogin (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_METHOD → Account.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.areaID (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.availableHosts (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.connectionMethod (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.databaseID (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.lastLoginName (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.loginName (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.peripheryID (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.serverUserName (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- Account.IConnectionManager — DECLARES_PROPERTY → Account.IConnectionManager.url (Runtime property descriptor)
- Account.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.destroy (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.getAnchorParams (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.init (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.refreshSpace (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.removeVehicle (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.spaceLoading (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.updateVehicle (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_METHOD → Account.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.inited (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.isModelLoaded (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.isPremium (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.space (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.spaceID (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.spaceInited (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.spacePath (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.videoCameraController (Runtime property descriptor)
- Account.IHangarSpace — DECLARES_PROPERTY → Account.IHangarSpace.visibilityMask (Runtime property descriptor)
- Account.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.clear (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getBattlesCount (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getCredentials (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getGuiCtx (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getPeripheryName (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getRegionCode (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.getServerSettings (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isAccountComplete (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.setAccountComplete (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.setCredentials (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.setServerSettings (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.update (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_METHOD → Account.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- Account.ILobbyContext — DECLARES_PROPERTY → Account.ILobbyContext.collectUiStats (Runtime property descriptor)
- Account.ILobbyContext — DECLARES_PROPERTY → Account.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- Account.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining._MapsTraining__getResult (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining._MapsTraining__onGetCacheResponse (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.getCache (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.getGeometryData (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.onAccountBecomePlayer (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.setAccount (Runtime class dictionary)
- Account.MapsTraining — DECLARES_METHOD → Account.MapsTraining.synchronize (Runtime class dictionary)
- Account.MapsTraining — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.NotificationItem — DECLARES_METHOD → Account.NotificationItem._NotificationItem__compare (Runtime class dictionary)
- Account.NotificationItem — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.OffersSyncData — DECLARES_METHOD → Account.OffersSyncData._synchronize (Runtime class dictionary)
- Account.OffersSyncData — INHERITS → account_helpers.AccountSyncData.BaseSyncDataCache (Runtime class __bases__)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem._PetSystem__onGetCacheResponse (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.activateEventDev (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.addFirstClickSynergy (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.addPetDev (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.addSynergyDev (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.buyPet (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.getCache (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.interactWithEvent (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.onAccountBecomePlayer (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.selectActiveBonus (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.selectActivePet (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.selectPetName (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.selectPetStateBehavior (Runtime class dictionary)
- Account.PetSystem — DECLARES_METHOD → Account.PetSystem.synchronize (Runtime class dictionary)
- Account.PetSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._PlayerAccount__cancelCommands (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._PlayerAccount__doCmd (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._PlayerAccount__getRequestID (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt2 (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt2Str (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt3 (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt3Str (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdInt4 (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdIntArr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdIntArrStrArr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdIntStr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdIntStrArr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdNoArgs (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdStr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._doCmdStrArr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._initTimeCorrection (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._subscribeForStream (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._synchronizeCacheDict (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._synchronizeCacheSimpleValue (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._synchronizeDisabledPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._synchronizeEventNotifications (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._synchronizeServerSettings (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount._update (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.activateClanBooster (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.activateGoodie (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.activatePersonalMissionsSeason (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.addBlueprintFragment (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.addCrewBooks (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.addEquipment (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.banUnbanUser (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.changeEventEnqueueData (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.createArenaFromQueue (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.deactivateClanBoosters (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueEventBattles (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueMapbox (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueMapsTraininig (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueRandom (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueRanked (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dequeueWinback (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.dismountEnhancement (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.doActions (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueEventBattles (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueMapbox (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueMapsTraininig (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueRandom (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueRanked (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.enqueueWinback (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.exchangeBlueprintsSale (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.flushArenaRelations (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.getPersonalMissionReward (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.getPersonalMissionsQuestRewards (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.getServerSettings (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.getUnpackedEventsData (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.handleKeyEvent (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.isInBattleQueue (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.logUXEvents (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.logXMPPEvents (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.makeDenunciation (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.messenger_onActionByServer_chat2 (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.objectsSelectionEnabled (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onArenaCreated (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onArenaJoinFailure (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onBecomeNonPlayer (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onBecomePlayer (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onCenterIsLongDisconnected (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onClanInfoReceived (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onCmdResponse (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onCmdResponseExt (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onDequeued (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onEnqueueFailure (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onEnqueued (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onGlobalMapReply (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onGlobalMapUpdate (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onIGRTypeChanged (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onKickedFromArena (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onKickedFromPrebattle (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onKickedFromQueue (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onKickedFromServer (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onPrebattleJoinFailure (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onPrebattleJoined (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onPrebattleLeft (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onSendPrebattleInvites (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onStreamComplete (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onTokenReceived (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitBrowserError (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitBrowserResultsSet (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitBrowserResultsUpdate (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitCallOk (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitError (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitNotify (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.onUnitUpdate (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.pausePersonalMissions (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.pawnFreeAwardList (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_acceptInvite (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_assign (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_assignGroup (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeArena (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeArenaVoip (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeComment (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeGameplaysMask (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeOpenStatus (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_changeRoundLength (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_createDev (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_createTraining (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_declineInvite (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_join (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_kick (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_leave (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_notReady (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_ready (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_sendInvites (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_swapGroupsWithinTeam (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_swapTeams (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_swapTeamsWithinGroup (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_teamNotReady (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.prb_teamReady (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.processInvitations (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveActiveArenas (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveConversionResults (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveMultipleOfferGifts (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveNotification (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveOfferGift (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receivePrebattleRoster (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receivePrebattles (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveQueueInfo (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.receiveServerStats (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.registerWithPlayerSatisfactionMgr (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.reloadShop (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.removeEquipment (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.removeGoodie (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestAccountDossier (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestMapsTrainingInitialConfiguration (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPlayerClanInfo (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPlayerGlobalRating (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPlayerInfo (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPlayersGlobalRating (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPrebattleRoster (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPrebattles (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestPrebattlesByName (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestQueueInfo (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestServerStats (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestSingleToken (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestToken (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestVehicleDossier (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.requestWGMBalanceInfo (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.resetPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.resyncDossiers (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.runQuest (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.selectPersonalMissions (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.sendNotificationReply (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.setEnhancement (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.setLanguage (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.setOfferBannerSeen (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.setServiceRecordCustomizations (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.showGUI (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.startWatchingReplay (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.submitPlayerSatisfactionRating (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.targetBlur (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.targetFocus (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.unlockPostProgressionTree (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.update (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.updatePrebattle (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_METHOD → Account.PlayerAccount.verifyFinPassword (Runtime class dictionary)
- Account.PlayerAccount — DECLARES_PROPERTY → Account.PlayerAccount._prbEntity (Runtime property descriptor)
- Account.PlayerAccount — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Account.PlayerAccount — INHERITS → ClientChat.ClientChat (Runtime class __bases__)
- Account.RangeStreamIDCallbacks — DECLARES_METHOD → Account.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence (Runtime class dictionary)
- Account.RangeStreamIDCallbacks — DECLARES_METHOD → Account.RangeStreamIDCallbacks.addRangeCallback (Runtime class dictionary)
- Account.RangeStreamIDCallbacks — DECLARES_METHOD → Account.RangeStreamIDCallbacks.clear (Runtime class dictionary)
- Account.RangeStreamIDCallbacks — DECLARES_METHOD → Account.RangeStreamIDCallbacks.delRangeCallback (Runtime class dictionary)
- Account.RangeStreamIDCallbacks — DECLARES_METHOD → Account.RangeStreamIDCallbacks.getCallbackForStreamID (Runtime class dictionary)
- Account.RangeStreamIDCallbacks — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.getCountry (Runtime class dictionary)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.getFlag (Runtime class dictionary)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.onAccountBecomePlayer (Runtime class dictionary)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.setAccount (Runtime class dictionary)
- Account.SPAFlags — DECLARES_METHOD → Account.SPAFlags.synchronize (Runtime class dictionary)
- Account.SPAFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics._SessionStatistics__onGetCacheResponse (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.getCache (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.onAccountBecomePlayer (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.resetStats (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.setAccount (Runtime class dictionary)
- Account.SessionStatistics — DECLARES_METHOD → Account.SessionStatistics.synchronize (Runtime class dictionary)
- Account.SessionStatistics — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- Account.StreamData — DECLARES_METHOD → Account.StreamData._asdict (Runtime class dictionary)
- Account.StreamData — DECLARES_METHOD → Account.StreamData._make (Runtime class dictionary)
- Account.StreamData — DECLARES_METHOD → Account.StreamData._replace (Runtime class dictionary)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.crc32 (Runtime property descriptor)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.data (Runtime property descriptor)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.isCorrupted (Runtime property descriptor)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.origCrc32 (Runtime property descriptor)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.origPacketLen (Runtime property descriptor)
- Account.StreamData — DECLARES_PROPERTY → Account.StreamData.packetLen (Runtime property descriptor)
- Account.StreamData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals._onCmdResponseReceived (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.getAvailableRentCount (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.getRentsPending (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.getRosterExpirationTime (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.getTotalRentCount (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.hasPartnership (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.isActive (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.isBlocked (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.onAccountBecomeNonPlayer (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.onAccountBecomePlayer (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.resetRentsPending (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.setAccount (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.setRentPending (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.setRentalTokensDev (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.simulateRentTank (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.synchronize (Runtime class dictionary)
- Account.TelecomRentals — DECLARES_METHOD → Account.TelecomRentals.togglePartnership (Runtime class dictionary)
- Account.TelecomRentals — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.TradeIn — DECLARES_METHOD → Account.TradeIn._onCmdResponseReceived (Runtime class dictionary)
- Account.TradeIn — DECLARES_METHOD → Account.TradeIn.addTokenDev (Runtime class dictionary)
- Account.TradeIn — DECLARES_METHOD → Account.TradeIn.removeTokenDev (Runtime class dictionary)
- Account.TradeIn — DECLARES_METHOD → Account.TradeIn.setAccount (Runtime class dictionary)
- Account.TradeIn — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.Winback — DECLARES_METHOD → Account.Winback.turnOffBattles (Runtime class dictionary)
- Account.Winback — INHERITS → __builtin__.object (Runtime class __bases__)
- Account._AccountRepository — DECLARES_PROPERTY → Account._AccountRepository.fileServerSettings (Runtime property descriptor)
- Account._AccountRepository — INHERITS → __builtin__.object (Runtime class __bases__)
- Account._ClientCommandProxy — DECLARES_METHOD → Account._ClientCommandProxy.perform (Runtime class dictionary)
- Account._ClientCommandProxy — DECLARES_METHOD → Account._ClientCommandProxy.setGateway (Runtime class dictionary)
- Account._ClientCommandProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.long — INHERITS → __builtin__.object (Runtime class __bases__)
- Account.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- Account — EXPOSES_RUNTIME_INSTANCE → Account._AccountRepository (Instance found in module global namespace)
- Account — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- Account — EXPOSES_RUNTIME_INSTANCE → ChatManager.ChatManager (Instance found in module global namespace)
- Account — EXPOSES_RUNTIME_INSTANCE → OfflineMapCreator.OfflineMapCreator (Instance found in module global namespace)
- Account — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Account — EXPOSES_RUNTIME_INSTANCE → gui.clans.clan_cache._ClanCache (Instance found in module global namespace)
- Account — IMPORTS → AccountCommands (Runtime module namespace reference)
- Account — IMPORTS → BigWorld (Runtime module namespace reference)
- Account — IMPORTS → ClientPrebattle (Runtime module namespace reference)
- Account — IMPORTS → Event (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.AccountSyncData (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.ClientBattleRoyale (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.ClientGoodies (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.CrewAccountController (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.CustomFilesCache (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.DossierCache (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.Inventory (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.QuestProgress (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.Shop (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.Stats (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_anonymizer (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_badges (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_blueprints (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_epic_meta_game (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_ranked (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.client_recycle_bin (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.settings_core.IntUserSettings (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.tokens (Runtime module namespace reference)
- Account — IMPORTS → account_helpers.vehicle_rotation (Runtime module namespace reference)
- Account — IMPORTS → copy (Runtime module namespace reference)
- Account — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- Account — IMPORTS → helpers.dependency (Runtime module namespace reference)
- Account — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- Account — IMPORTS → items.tankmen (Runtime module namespace reference)
- Account — IMPORTS → logging (Runtime module namespace reference)
- Account — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- Account — IMPORTS → shared_utils.account_helpers.BattleResultsCache (Runtime module namespace reference)
- Account — IMPORTS → shared_utils.account_helpers.ClientInvitations (Runtime module namespace reference)
- Account — IMPORTS → typing (Runtime module namespace reference)
- Account — IMPORTS → weakref (Runtime module namespace reference)
- Account — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:55Z | runtime_introspection | Read-only REPL inventory: 728 symbols and 736 relationships.
