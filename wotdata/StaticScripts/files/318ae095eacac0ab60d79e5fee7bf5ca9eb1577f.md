# Static script analysis

- Source: scripts/client/messenger/storage/shown_messages_storage.py
- Source type: loose
- Package: 
- SHA-1: d1942429c95ac458238a63c10df415ace4eddc29
- Status: **SOURCE_PARSED**
- Module: shown_messages_storage

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ShownMessagesStorage — class (line 6)
  - Bases: SimpleCachedStorage
- ShownMessagesStorage.__slots__ — assignment (line 7)
- ShownMessagesStorage.__init__ — method (line 9)
  - Arguments: self
- ShownMessagesStorage.__repr__ — method (line 13)
  - Arguments: self
- ShownMessagesStorage.clear — method (line 16)
  - Arguments: self
- ShownMessagesStorage.getMessages — method (line 20)
  - Arguments: self; channelID
- ShownMessagesStorage.setMessages — method (line 23)
  - Arguments: self; channelID; messageIDs
- ShownMessagesStorage._getCachedData — method (line 26)
  - Arguments: self
- ShownMessagesStorage._setCachedData — method (line 29)
  - Arguments: self; data

## Imports and inheritance

- shown_messages_storage -> __future__ (IMPORTS, line 2)
- shown_messages_storage -> future.utils (IMPORTS, line 3)
- shown_messages_storage -> messenger.storage.local_cache (IMPORTS, line 4)
- shown_messages_storage.ShownMessagesStorage -> SimpleCachedStorage (INHERITS, line 6)

## Function and method calls

- ShownMessagesStorage.__init__ -> super().__init__ (line 10)
- ShownMessagesStorage.__init__ -> super (line 10)
- ShownMessagesStorage.__repr__ -> format (line 14)
- ShownMessagesStorage.__repr__ -> id (line 14)
- ShownMessagesStorage.clear -> self.__channelShownMessageIDs.clear (line 17)
- ShownMessagesStorage.clear -> super().clear (line 18)
- ShownMessagesStorage.clear -> super (line 18)
- ShownMessagesStorage.getMessages -> self.__channelShownMessageIDs.get (line 21)
- ShownMessagesStorage._getCachedData -> listitems (line 27)
- ShownMessagesStorage._setCachedData -> isinstance (line 33)
- ShownMessagesStorage._setCachedData -> len (line 35)

## Attribute access

- super().__init__ [LOAD] (line 10)
- self.__channelShownMessageIDs [STORE] (line 11)
- format [LOAD] (line 14)
- self.__channelShownMessageIDs.clear [LOAD] (line 17)
- self.__channelShownMessageIDs [LOAD] (line 17)
- super().clear [LOAD] (line 18)
- self.__channelShownMessageIDs.get [LOAD] (line 21)
- self.__channelShownMessageIDs [LOAD] (line 21)
- self.__channelShownMessageIDs [LOAD] (line 24)
- self.__channelShownMessageIDs [LOAD] (line 27)
- self.__channelShownMessageIDs [STORE] (line 30)
- self.__channelShownMessageIDs [LOAD] (line 38)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ShownMessagesStorage.__init__ (line 11)
- RETURN in ShownMessagesStorage.__repr__ (line 14)
- RETURN in ShownMessagesStorage.getMessages (line 21)
- RETURN in ShownMessagesStorage._getCachedData (line 27)
- ATTRIBUTE_ASSIGNMENT in ShownMessagesStorage._setCachedData (line 30)
- IF in ShownMessagesStorage._setCachedData (line 31)
- FOR in ShownMessagesStorage._setCachedData (line 32)
- IF in ShownMessagesStorage._setCachedData (line 33)
- IF in ShownMessagesStorage._setCachedData (line 35)

## Name references

- super in ShownMessagesStorage.__init__ (line 10)
- ShownMessagesStorage in ShownMessagesStorage.__init__ (line 10)
- self in ShownMessagesStorage.__init__ (line 10)
- self in ShownMessagesStorage.__init__ (line 11)
- id in ShownMessagesStorage.__repr__ (line 14)
- self in ShownMessagesStorage.__repr__ (line 14)
- self in ShownMessagesStorage.clear (line 17)
- super in ShownMessagesStorage.clear (line 18)
- ShownMessagesStorage in ShownMessagesStorage.clear (line 18)
- self in ShownMessagesStorage.clear (line 18)
- self in ShownMessagesStorage.getMessages (line 21)
- channelID in ShownMessagesStorage.getMessages (line 21)
- self in ShownMessagesStorage.setMessages (line 24)
- channelID in ShownMessagesStorage.setMessages (line 24)
- messageIDs in ShownMessagesStorage.setMessages (line 24)
- listitems in ShownMessagesStorage._getCachedData (line 27)
- self in ShownMessagesStorage._getCachedData (line 27)
- self in ShownMessagesStorage._setCachedData (line 30)
- data in ShownMessagesStorage._setCachedData (line 31)
- data in ShownMessagesStorage._setCachedData (line 32)
- isinstance in ShownMessagesStorage._setCachedData (line 33)
- item in ShownMessagesStorage._setCachedData (line 33)
- tuple in ShownMessagesStorage._setCachedData (line 33)
- len in ShownMessagesStorage._setCachedData (line 35)
- item in ShownMessagesStorage._setCachedData (line 35)
- item in ShownMessagesStorage._setCachedData (line 37)
- self in ShownMessagesStorage._setCachedData (line 38)
- channelID in ShownMessagesStorage._setCachedData (line 38)
- shownMessageIDs in ShownMessagesStorage._setCachedData (line 38)
