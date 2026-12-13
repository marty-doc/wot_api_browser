# Static script analysis

- Source: scripts/client/messenger/formatters/users_messages.pyc
- Source type: loose
- Package: 
- SHA-1: f92edf9aa2c94853b3c77751336b2e0e0886e375
- Status: **BYTECODE_DECOMPILED**
- Module: users_messages

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _userTransferUserMsgKeys — assignment (line 7)
- getUserActionReceivedMessage — function (line 16)
  - Arguments: actionIndex; user
- getUserActionReceivedMessage.message — assignment (line 21)
- getUserActionReceivedMessage.message — assignment (line 23)
- getBroadcastIsInCoolDownMessage — function (line 27)
  - Arguments: coolDown
- makeFriendshipRequestText — function (line 31)
  - Arguments: user; error
- makeFriendshipRequestText.result — assignment (line 32)
- makeFriendshipRequestText.text — assignment (line 33)
- makeFriendshipRequestText.text — assignment (line 36)

## Imports and inheritance

- users_messages -> __future__ (IMPORTS, line 2)
- users_messages -> gui (IMPORTS, line 3)
- users_messages -> helpers (IMPORTS, line 4)
- users_messages -> messenger.m_constants (IMPORTS, line 5)
- users_messages -> messenger.proto.xmpp.xmpp_constants (IMPORTS, line 6)

## Function and method calls

- getUserActionReceivedMessage -> i18n.makeString (line 21)
- getUserActionReceivedMessage -> user.getFullName (line 21)
- getBroadcastIsInCoolDownMessage -> i18n.makeString (line 28)
- makeFriendshipRequestText -> makeHtmlString (line 33)
- makeFriendshipRequestText -> user.getFullName (line 33)
- makeFriendshipRequestText -> result.append (line 34)
- makeFriendshipRequestText -> makeHtmlString (line 36)
- makeFriendshipRequestText -> error.getErrorName (line 36)
- makeFriendshipRequestText -> user.getFullName (line 36)
- makeFriendshipRequestText -> result.append (line 38)
- makeFriendshipRequestText -> join (line 39)

## Attribute access

- USER_ACTION_ID.FRIEND_ADDED [LOAD] (line 7)
- USER_ACTION_ID.IGNORED_ADDED [LOAD] (line 8)
- USER_ACTION_ID.TMP_IGNORED_ADDED [LOAD] (line 9)
- USER_ACTION_ID.MUTE_SET [LOAD] (line 10)
- USER_ACTION_ID.MUTE_UNSET [LOAD] (line 11)
- USER_ACTION_ID.FRIEND_REMOVED [LOAD] (line 12)
- USER_ACTION_ID.IGNORED_REMOVED [LOAD] (line 13)
- USER_ACTION_ID.TMP_IGNORED_REMOVED [LOAD] (line 14)
- GUI_SETTINGS.voiceChat [LOAD] (line 17)
- USER_ACTION_ID.MUTE_SET [LOAD] (line 17)
- USER_ACTION_ID.MUTE_UNSET [LOAD] (line 17)
- i18n.makeString [LOAD] (line 21)
- user.getFullName [LOAD] (line 21)
- i18n.makeString [LOAD] (line 28)
- user.getFullName [LOAD] (line 33)
- result.append [LOAD] (line 34)
- error.getErrorName [LOAD] (line 36)
- user.getFullName [LOAD] (line 36)
- CONTACT_LIMIT.ROSTER_MAX_COUNT [LOAD] (line 37)
- result.append [LOAD] (line 38)
- join [LOAD] (line 39)

## Control flow and exception handling

- IF in getUserActionReceivedMessage (line 17)
- RETURN in getUserActionReceivedMessage (line 18)
- IF in getUserActionReceivedMessage (line 20)
- RETURN in getUserActionReceivedMessage (line 24)
- RETURN in getBroadcastIsInCoolDownMessage (line 28)
- IF in makeFriendshipRequestText (line 35)
- RETURN in makeFriendshipRequestText (line 39)

## Name references

- USER_ACTION_ID in users_messages (line 7)
- USER_ACTION_ID in users_messages (line 8)
- USER_ACTION_ID in users_messages (line 9)
- USER_ACTION_ID in users_messages (line 10)
- USER_ACTION_ID in users_messages (line 11)
- USER_ACTION_ID in users_messages (line 12)
- USER_ACTION_ID in users_messages (line 13)
- USER_ACTION_ID in users_messages (line 14)
- MESSENGER_I18N_FILE in users_messages (line 7)
- MESSENGER_I18N_FILE in users_messages (line 8)
- MESSENGER_I18N_FILE in users_messages (line 9)
- MESSENGER_I18N_FILE in users_messages (line 10)
- MESSENGER_I18N_FILE in users_messages (line 11)
- MESSENGER_I18N_FILE in users_messages (line 12)
- MESSENGER_I18N_FILE in users_messages (line 13)
- MESSENGER_I18N_FILE in users_messages (line 14)
- GUI_SETTINGS in getUserActionReceivedMessage (line 17)
- actionIndex in getUserActionReceivedMessage (line 17)
- USER_ACTION_ID in getUserActionReceivedMessage (line 17)
- USER_ACTION_ID in getUserActionReceivedMessage (line 17)
- actionIndex in getUserActionReceivedMessage (line 20)
- _userTransferUserMsgKeys in getUserActionReceivedMessage (line 20)
- i18n in getUserActionReceivedMessage (line 21)
- _userTransferUserMsgKeys in getUserActionReceivedMessage (line 21)
- actionIndex in getUserActionReceivedMessage (line 21)
- user in getUserActionReceivedMessage (line 21)
- None in getUserActionReceivedMessage (line 23)
- message in getUserActionReceivedMessage (line 24)
- i18n in getBroadcastIsInCoolDownMessage (line 28)
- MESSENGER_I18N_FILE in getBroadcastIsInCoolDownMessage (line 28)
- coolDown in getBroadcastIsInCoolDownMessage (line 28)
- makeHtmlString in makeFriendshipRequestText (line 33)
- user in makeFriendshipRequestText (line 33)
- result in makeFriendshipRequestText (line 34)
- text in makeFriendshipRequestText (line 34)
- error in makeFriendshipRequestText (line 35)
- makeHtmlString in makeFriendshipRequestText (line 36)
- error in makeFriendshipRequestText (line 36)
- user in makeFriendshipRequestText (line 36)
- CONTACT_LIMIT in makeFriendshipRequestText (line 37)
- result in makeFriendshipRequestText (line 38)
- text in makeFriendshipRequestText (line 38)
- result in makeFriendshipRequestText (line 39)
