# Account runtime API

- Module: Account
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:37Z
- Symbols: 728
- Resources: 0

## Runtime symbols

### Account

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 106, 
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
  "attribute_count": 56, 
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
  "attribute_count": 42, 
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
  "attribute_count": 169, 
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
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "doCmdMethod", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "int_", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "int4", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "arr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "intArr", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "repDict", 
      "diffDict", 
      "key", 
      "syncMode", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "accountPropName", 
      "diffDict", 
      "key", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "triggerEvents", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boosterId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branches", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fragmentTypeCD", 
      "requestedCount", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "restrType", 
      "banPeriod", 
      "reason", 
      "isBan", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doActionsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mapGeometryID", 
      "vehCompDescr", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "gameplaysMask", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1048575", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "needTamkman", 
      "tmanNation", 
      "tmanInnation", 
      "roleID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "0", 
      "0", 
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intArr", 
      "strArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "violatorKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clanDBID", 
      "clanName", 
      "clanAbbrev", 
      "clanMotto", 
      "clanDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dbID", 
      "name", 
      "clanDBID", 
      "clanAbbrev", 
      "prebattleID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "streamID", 
      "desc", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.Account.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "enable", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVoipChannels", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "comment", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isOpened", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roundLength", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "comment", 
      "bonusType", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "2"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "isOpened", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "clusterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "groupA", 
      "groupB", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "force", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenas"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chosenGifts", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "giftID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/func_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.Account.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodieID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "prbType", 
      "sort_key", 
      "idle", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prbType", 
      "idle", 
      "creatorMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "intArg1", 
      "intArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullResync"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notificationID", 
      "purge", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "enhancementID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "language"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offerID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ribbon", 
      "background", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filename", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleName", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Account.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Account", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finPassword", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.AccountInputHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "Account.AccountInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.AccountInputHandler.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.AccountInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.AccountInputHandler.handleMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.AccountInputHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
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
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.setAchievementsLayout

- Kind: method
- Signature: (self, layout, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layout", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Achievements20.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Achievements20", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/achievements20.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.BattlePassManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.BattlePassManager.activateChapter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.BattlePassManager.getCache

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.BattlePassManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.BattlePassManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.BattlePassManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.BattlePassManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/battle_pass.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.activateChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.completeActiveChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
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
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.completeActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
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
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.failActiveQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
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
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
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
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.resetChallengeProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.restartChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "challengeId", 
      "isFree", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.setActiveChallengeAttempts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "amount", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.setChallengeCompletions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "challengeID", 
      "amount", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.setChallengeRestartsUsed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "challengeID", 
      "amount", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.surrenderChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "challengeId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Challenges.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.Challenges", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/challenges.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "channelID", 
      "command", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "ignoreCooldown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__baseChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "command", 
      "channelID", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "ignoreCooldown", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      "", 
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__baseInviteCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "command", 
      "inviteType", 
      "receiverName", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "0", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__dataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__getChatActionCallbacks

- Kind: method
- Signature: (self, action, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__inviteDataTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__onReceiveInvite

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatActionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__receiveStreamedData

- Kind: method
- Signature: (self, streamID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "streamID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._ClientChat__systemMessageTimeProcessor

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat._processChatError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "action", 
      "channelId", 
      "chatError", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.acceptPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.acquireRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.addFriend

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "friendID", 
      "friendName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.addIgnored

- Kind: method
- Signature: (self, ignoredID, ignoredName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ignoredID", 
      "ignoredName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.broadcast

- Kind: method
- Signature: (self, channelId, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelId", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.createBarterInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "receiverName", 
      "auxText", 
      "itemID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.createChatChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelName", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.createPrebattleInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "receiverName", 
      "auxText", 
      "prebattleID", 
      "prebattleType", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.createPrivate

- Kind: method
- Signature: (self, friendID, friendName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "friendID", 
      "friendName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.destroyChatChannel

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.enterChat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channelId", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.findChatChannels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sample", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.findUsers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userNamePattern", 
      "onlineMode", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.getActiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.getArchiveInvites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.getChannelInfoById

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.leaveChat

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.logVivoxLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.onChatAction

- Kind: method
- Signature: (self, chatActionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chatActionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.onChatActionFailure

- Kind: method
- Signature: (self, actionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.rejectInvite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "inviteID", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.removeFriend

- Kind: method
- Signature: (self, friendID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.removeIgnored

- Kind: method
- Signature: (self, ignoredID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoredID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestChatChannelMembers

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestChatChannelMembersCount

- Kind: method
- Signature: (self, channelId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestFriendStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "friendID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestLastSysMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestSystemChatChannels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestUsersRoster

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.requestVOIPCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changePwd"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.sendChannelChatCommand

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "channelID", 
      "command", 
      "int64Arg", 
      "int16Arg", 
      "stringArg1", 
      "stringArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.setChatActionsCallbacks

- Kind: method
- Signature: (self, callbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callbacks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.subscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientChat.unsubscribeChatAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientChat", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "callback", 
      "action", 
      "channelId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/ClientChat.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.ClientGlobalMap._ClientGlobalMap__getNextRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap._removeBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap._removeBattleUnit

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap._unpackBattle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap._unpackBattleUnit

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.joinBattle

- Kind: method
- Signature: (self, battleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.keepAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.onGlobalMapReply

- Kind: method
- Signature: (self, reqID, resultCode, resultString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reqID", 
      "resultCode", 
      "resultString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.onGlobalMapUpdate

- Kind: method
- Signature: (self, packedOps, packedUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedOps", 
      "packedUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.setAccount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.setDevMode

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientGlobalMap.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientGlobalMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientGlobalMap.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.left

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.onError

- Kind: method
- Signature: (self, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.onResultsSet

- Kind: method
- Signature: (self, pickledBrowserResultsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pickledBrowserResultsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.onResultsUpdate

- Kind: method
- Signature: (self, pickledBrowserUpdatesDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pickledBrowserUpdatesDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.recenter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetRating", 
      "unitTypeFlags", 
      "showOtherLocations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.right

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitTypeFlags", 
      "showOtherLocations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "False"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitBrowser.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitBrowser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr._callAPI

- Kind: method
- Signature: (self, methodName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "methodName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.ClientUnitMgr._clearUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr._doUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "uint64Arg", 
      "int32Arg", 
      "strArg", 
      "unitMgrID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      "0"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr._restore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.doCustomUnitCmd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "unitMgrID", 
      "uint64Arg", 
      "int32Arg", 
      "strArg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.invite

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.join

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-2"
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.onUnitCallOk

- Kind: method
- Signature: (self, requestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.onUnitError

- Kind: method
- Signature: (self, requestID, unitMgrID, errorCode, errorString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "unitMgrID", 
      "errorCode", 
      "errorString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.onUnitNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "notifyCode", 
      "notifyString", 
      "argsList"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.onUnitUpdate

- Kind: method
- Signature: (self, unitMgrID, packedUnit, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "unitMgrID", 
      "packedUnit", 
      "packedOps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ClientUnitMgr.setAllRosterSlots

- Kind: method
- Signature: (self, rosterDefsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ClientUnitMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rosterDefsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/ClientUnitMgr.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 9, 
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
  "owner_class": "Account.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ContactInfo.getLoginDataSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ContactInfo.readLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.ContactInfo.writeLocalLoginData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ContactInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ContactInfo.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags._DogTags__handleSynchNotifications

- Kind: method
- Signature: (self, dogTagsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTagsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags._DogTags__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags._DogTags__onUpdatePlayerDTCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags._makeDisplayableDT

- Kind: method
- Signature: (clanProfile, playerDT)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "clanProfile", 
      "playerDT"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.equipDT

- Kind: method
- Signature: (background, engraving)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "background", 
      "engraving"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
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
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getComponentProgress

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getDisplayableDT

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getDisplayableDTForComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compIds", 
      "clanProfile"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getDogTagComponentForAccount

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getSkillData

- Kind: method
- Signature: (self, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getUnlockedComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getUnseenComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getUnseenCoupledComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.getUnseenCustomizableComps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.isSynchronized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.lockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.setProgressDev

- Kind: method
- Signature: (self, compId, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compId", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.unlockAllComponentsDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.unlockComponentsDev

- Kind: method
- Signature: (self, componentIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.updatePlayerDT

- Kind: method
- Signature: (self, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.updateSetting

- Kind: method
- Signature: (self, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.DogTags.updateSettings

- Kind: method
- Signature: (self, showVictimsDogTag, showDogTagToKiller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.DogTags", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "showVictimsDogTag", 
      "showDogTagToKiller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/dog_tags.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 28, 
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
  "owner_class": "Account.EVENT_CLIENT_DATA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "id"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 3969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager._FestivityManager__onGetResponse

- Kind: method
- Signature: (self, itemName, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemName", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager.get

- Kind: method
- Signature: (self, itemName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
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
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.FestivityManager.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.FestivityManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/festivity_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GameRestrictions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "Account.GameRestrictions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/game_restrictions.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GameRestrictions.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions", 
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
    "filename": "scripts/client/account_helpers/game_restrictions.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GameRestrictions.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/game_restrictions.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GameRestrictions.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/game_restrictions.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GameRestrictions.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GameRestrictions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/game_restrictions.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "Account.GiftSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem", 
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
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem.requestGiftsHistory

- Kind: method
- Signature: (self, reqEventIds, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reqEventIds", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.GiftSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.GiftSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/gift_system.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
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
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 47, 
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
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### Account.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.ILobbyContext", 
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

### Account.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.LOG_ERROR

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

### Account.LOG_WARNING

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
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.MapsTraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progress", 
      "vehType", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining._MapsTraining__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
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
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.getGeometryData

- Kind: method
- Signature: (self, geometryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "geometryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.MapsTraining.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.MapsTraining", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.NotificationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "Account.NotificationItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.OffersSyncData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "Account.OffersSyncData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/sync_data.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PREBATTLE_INVITE_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 42, 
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
  "attribute_count": 15, 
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
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.activateEventDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.addFirstClickSynergy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.addPetDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.addSynergyDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "petID", 
      "synergyPoints", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.buyPet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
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
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.interactWithEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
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
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.selectActiveBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.selectActivePet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "petId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.selectPetName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "petID", 
      "nameID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.selectPetStateBehavior

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stateBehavior", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PetSystem.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PetSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/pet_system.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 169, 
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
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._PlayerAccount__doCmd

- Kind: method
- Signature: (self, doCmdMethod, cmd, callback, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "doCmdMethod", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount._PlayerAccount__getRequestID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt

- Kind: method
- Signature: (self, cmd, int_, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "int_", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt2

- Kind: method
- Signature: (self, cmd, int1, int2, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt2Str

- Kind: method
- Signature: (self, cmd, int1, int2, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt3

- Kind: method
- Signature: (self, cmd, int1, int2, int3, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt3Str

- Kind: method
- Signature: (self, cmd, int1, int2, int3, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdInt4

- Kind: method
- Signature: (self, cmd, int1, int2, int3, int4, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "int2", 
      "int3", 
      "int4", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdIntArr

- Kind: method
- Signature: (self, cmd, arr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "arr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdIntArrStrArr

- Kind: method
- Signature: (self, cmd, intArr, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "intArr", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2039, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdIntStr

- Kind: method
- Signature: (self, cmd, int1, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdIntStrArr

- Kind: method
- Signature: (self, cmd, int1, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "cmd", 
      "int1", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdNoArgs

- Kind: method
- Signature: (self, cmd, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdStr

- Kind: method
- Signature: (self, cmd, s, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "s", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1979, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._doCmdStrArr

- Kind: method
- Signature: (self, cmd, strArr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "cmd", 
      "strArr", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._initTimeCorrection

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._synchronizeCacheDict

- Kind: method
- Signature: (self, repDict, diffDict, key, syncMode, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "repDict", 
      "diffDict", 
      "key", 
      "syncMode", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._synchronizeCacheSimpleValue

- Kind: method
- Signature: (self, accountPropName, diffDict, key, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "accountPropName", 
      "diffDict", 
      "key", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._synchronizeDisabledPersonalMissions

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._synchronizeEventNotifications

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._synchronizeServerSettings

- Kind: method
- Signature: (self, diffDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diffDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount._update

- Kind: method
- Signature: (self, triggerEvents, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "triggerEvents", 
      "diff"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.activateClanBooster

- Kind: method
- Signature: (self, boosterId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "boosterId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.activateGoodie

- Kind: method
- Signature: (self, goodieID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.activatePersonalMissionsSeason

- Kind: method
- Signature: (self, branches, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "branches", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.addBlueprintFragment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fragmentTypeCD", 
      "requestedCount", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.addCrewBooks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "book", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.addEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.banUnbanUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "restrType", 
      "banPeriod", 
      "reason", 
      "isBan", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.changeEventEnqueueData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.createArenaFromQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.deactivateClanBoosters

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueEventBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueMapbox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueMapsTraininig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueRandom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueRanked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dequeueWinback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.dismountEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.doActions

- Kind: method
- Signature: (self, doActionsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "doActionsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueEventBattles

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueMapbox

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueMapsTraininig

- Kind: method
- Signature: (self, mapGeometryID, vehCompDescr, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mapGeometryID", 
      "vehCompDescr", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueRandom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "gameplaysMask", 
      "arenaTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1048575", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueRanked

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.enqueueWinback

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.exchangeBlueprintsSale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.flushArenaRelations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.getPersonalMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "needTamkman", 
      "tmanNation", 
      "tmanInnation", 
      "roleID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False", 
      "0", 
      "0", 
      "1", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.getPersonalMissionsQuestRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.getUnpackedEventsData

- Kind: method
- Signature: (self, typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.isInBattleQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.logUXEvents

- Kind: method
- Signature: (self, intArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.logXMPPEvents

- Kind: method
- Signature: (self, intArr, strArr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intArr", 
      "strArr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.makeDenunciation

- Kind: method
- Signature: (self, violatorID, topicID, violatorKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "violatorID", 
      "topicID", 
      "violatorKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.messenger_onActionByServer_chat2

- Kind: method
- Signature: (self, actionID, reqID, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "reqID", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.objectsSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onArenaCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onArenaJoinFailure

- Kind: method
- Signature: (self, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onCenterIsLongDisconnected

- Kind: method
- Signature: (self, isLongDisconnected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLongDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onClanInfoReceived

- Kind: method
- Signature: (self, clanDBID, clanName, clanAbbrev, clanMotto, clanDescription)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "clanDBID", 
      "clanName", 
      "clanAbbrev", 
      "clanMotto", 
      "clanDescription"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onCmdResponse

- Kind: method
- Signature: (self, requestID, resultID, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onCmdResponseExt

- Kind: method
- Signature: (self, requestID, resultID, errorStr, ext)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "requestID", 
      "resultID", 
      "errorStr", 
      "ext"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onDequeued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onEnqueueFailure

- Kind: method
- Signature: (self, queueType, errorCode, errorStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "errorCode", 
      "errorStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onEnqueued

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onGlobalMapReply

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onGlobalMapUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onIGRTypeChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onKickedFromArena

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onKickedFromPrebattle

- Kind: method
- Signature: (self, reasonCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reasonCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onKickedFromQueue

- Kind: method
- Signature: (self, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onPrebattleJoinFailure

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onPrebattleJoined

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onPrebattleLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onSendPrebattleInvites

- Kind: method
- Signature: (self, dbID, name, clanDBID, clanAbbrev, prebattleID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dbID", 
      "name", 
      "clanDBID", 
      "clanAbbrev", 
      "prebattleID", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onStreamComplete

- Kind: method
- Signature: (self, streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "streamID", 
      "desc", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitBrowserError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitBrowserResultsSet

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitBrowserResultsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitCallOk

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitError

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitNotify

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.onUnitUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account.PlayerAccount.pausePersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, enable, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "enable", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.pawnFreeAwardList

- Kind: method
- Signature: (self, questType, questID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_acceptInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_assign

- Kind: method
- Signature: (self, playerID, roster, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_assignGroup

- Kind: method
- Signature: (self, playerID, roster, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "playerID", 
      "roster", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeArena

- Kind: method
- Signature: (self, arenaTypeID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeArenaVoip

- Kind: method
- Signature: (self, arenaVoipChannels, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVoipChannels", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeComment

- Kind: method
- Signature: (self, comment, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "comment", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeGameplaysMask

- Kind: method
- Signature: (self, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeOpenStatus

- Kind: method
- Signature: (self, isOpened, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isOpened", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_changeRoundLength

- Kind: method
- Signature: (self, roundLength, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "roundLength", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_createDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "comment", 
      "bonusType", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      "2"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_createTraining

- Kind: method
- Signature: (self, arenaTypeID, roundLength, isOpened, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "roundLength", 
      "isOpened", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_declineInvite

- Kind: method
- Signature: (self, prebattleID, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_join

- Kind: method
- Signature: (self, prebattleID, clusterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "clusterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_kick

- Kind: method
- Signature: (self, playerID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "playerID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_leave

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_notReady

- Kind: method
- Signature: (self, state, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_ready

- Kind: method
- Signature: (self, vehInvID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_sendInvites

- Kind: method
- Signature: (self, accountsToInvite, comment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountsToInvite", 
      "comment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_swapGroupsWithinTeam

- Kind: method
- Signature: (self, team, groupA, groupB, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "groupA", 
      "groupB", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_swapTeams

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_swapTeamsWithinGroup

- Kind: method
- Signature: (self, group, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "group", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_teamNotReady

- Kind: method
- Signature: (self, team, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.prb_teamReady

- Kind: method
- Signature: (self, team, force, gameplaysMask, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "team", 
      "force", 
      "gameplaysMask", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.processInvitations

- Kind: method
- Signature: (self, invitations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invitations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveActiveArenas

- Kind: method
- Signature: (self, arenas)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenas"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveConversionResults

- Kind: method
- Signature: (self, resultsDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resultsDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveMultipleOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chosenGifts", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notification"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveOfferGift

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offerID", 
      "giftID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receivePrebattleRoster

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receivePrebattles

- Kind: method
- Signature: (self, isSuccess, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSuccess", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveQueueInfo

- Kind: method
- Signature: (self, queueInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queueInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.receiveServerStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.registerWithPlayerSatisfactionMgr

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/func_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Account.PlayerAccount.reloadShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.removeEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "deviceID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.removeGoodie

- Kind: method
- Signature: (self, goodieID, count, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodieID", 
      "count", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestAccountDossier

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestMapsTrainingInitialConfiguration

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPlayerClanInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPlayerGlobalRating

- Kind: method
- Signature: (self, accountID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPlayerInfo

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPlayersGlobalRating

- Kind: method
- Signature: (self, accountIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPrebattleRoster

- Kind: method
- Signature: (self, prebattleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPrebattles

- Kind: method
- Signature: (self, prbType, sort_key, idle, start, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "prbType", 
      "sort_key", 
      "idle", 
      "start", 
      "end"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestPrebattlesByName

- Kind: method
- Signature: (self, prbType, idle, creatorMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prbType", 
      "idle", 
      "creatorMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestQueueInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "queueType", 
      "intArg1", 
      "intArg2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestServerStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestSingleToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestToken

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "requestID", 
      "tokenType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehTypeCompDescr", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.requestWGMBalanceInfo

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.resetPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.resyncDossiers

- Kind: method
- Signature: (self, isFullResync)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFullResync"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.runQuest

- Kind: method
- Signature: (self, questType, questIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questType", 
      "questIDs", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.selectPersonalMissions

- Kind: method
- Signature: (self, personalMissionsIDs, questType, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "personalMissionsIDs", 
      "questType", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.sendNotificationReply

- Kind: method
- Signature: (self, notificationID, purge, actionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "notificationID", 
      "purge", 
      "actionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.setEnhancement

- Kind: method
- Signature: (self, vehicleInvID, slot, enhancementID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "slot", 
      "enhancementID", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.setLanguage

- Kind: method
- Signature: (self, language)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "language"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.setOfferBannerSeen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offerID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.setServiceRecordCustomizations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ribbon", 
      "background", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.showGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.startWatchingReplay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filename", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.submitPlayerSatisfactionRating

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.targetBlur

- Kind: method
- Signature: (self, prevEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.targetFocus

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.unlockPostProgressionTree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleName", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.updatePrebattle

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateType", 
      "argStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.PlayerAccount.verifyFinPassword

- Kind: method
- Signature: (self, finPassword, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.PlayerAccount", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "finPassword", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 1712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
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
  "attribute_count": 5, 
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
  "owner_class": "Account.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "range"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.RangeStreamIDCallbacks.addRangeCallback

- Kind: method
- Signature: (self, range, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "range", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.RangeStreamIDCallbacks.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.RangeStreamIDCallbacks.delRangeCallback

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "range"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.RangeStreamIDCallbacks.getCallbackForStreamID

- Kind: method
- Signature: (self, streamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "streamID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags.getFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SPAFlags.synchronize

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SPAFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/spa_flags.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 7, 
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
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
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
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.resetStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SessionStatistics.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.SessionStatistics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/session_statistics.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 10, 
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
  "owner_class": "Account.StreamData", 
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

### Account.StreamData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StreamData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "Account.StreamData", 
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

### Account.StreamData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StreamData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "Account.StreamData", 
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
  "attribute_count": 19, 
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
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.getAvailableRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.getRentsPending

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.getRosterExpirationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.getTotalRentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.hasPartnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.resetRentsPending

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.setRentPending

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.setRentalTokensDev

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.simulateRentTank

- Kind: method
- Signature: (self, tankId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TelecomRentals.togglePartnership

- Kind: method
- Signature: (self, partnershipState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TelecomRentals", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partnershipState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/telecom_rentals.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TradeIn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "Account.TradeIn", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "resultID", 
      "requestID", 
      "errorStr", 
      "errorMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TradeIn.addTokenDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "expiryTimeOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "86400"
    ], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TradeIn.removeTokenDev

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.TradeIn.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account.TradeIn", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/trade_in.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.Winback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "Account.Winback", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/winback.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._AccountRepository

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "attribute_count": 3, 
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
  "owner_class": "Account._ClientCommandProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandName"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Account._ClientCommandProxy.setGateway

- Kind: method
- Signature: (self, commandGateway)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Account._ClientCommandProxy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commandGateway"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._isInt

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._isIntList

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "l"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._isList

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._isStr

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account._isStrList

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "l"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/Account.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.isDeveloperFunc

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/func_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 6, 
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

### Account.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Account.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### Account.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T11:45:37Z | runtime_introspection | Read-only REPL inventory: 728 symbols and 736 relationships.
