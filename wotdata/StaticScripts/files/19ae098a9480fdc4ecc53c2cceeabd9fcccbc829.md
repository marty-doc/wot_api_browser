# Static script analysis

- Source: scripts/client/messenger/gui/Scaleform/view/lobby/ChannelComponent.pyc
- Source type: loose
- Package: 
- SHA-1: 4d50579b3f5c6bd0c6de5c691dbab5f339431489
- Status: **BYTECODE_DECOMPILED**
- Module: ChannelComponent

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _R_SQUAD — assignment (line 10)
- ChannelComponent — class (line 12)
  - Bases: ChannelComponentMeta
- ChannelComponent.__init__ — method (line 14)
  - Arguments: self
- ChannelComponent.__del__ — method (line 18)
  - Arguments: self
- ChannelComponent.setController — method (line 21)
  - Arguments: self; controller
- ChannelComponent.removeController — method (line 30)
  - Arguments: self
- ChannelComponent.close — method (line 37)
  - Arguments: self
- ChannelComponent.close.ctrl — assignment (line 38)
- ChannelComponent.minimize — method (line 42)
  - Arguments: self
- ChannelComponent.minimize.ctrl — assignment (line 43)
- ChannelComponent.getMessageMaxLength — method (line 49)
  - Arguments: self
- ChannelComponent.onLinkClick — method (line 52)
  - Arguments: self; linkCode
- ChannelComponent.isJoined — method (line 55)
  - Arguments: self
- ChannelComponent.isJoined.isJoined — assignment (line 56)
- ChannelComponent.isJoined.isJoined — assignment (line 58)
- ChannelComponent.sendMessage — method (line 61)
  - Arguments: self; message
- ChannelComponent.sendMessage.result — assignment (line 62)
- ChannelComponent.sendMessage.result — assignment (line 64)
- ChannelComponent.getHistory — method (line 67)
  - Arguments: self
- ChannelComponent.getHistory.result — assignment (line 68)
- ChannelComponent.getHistory.result — assignment (line 70)
- ChannelComponent.addNotification — method (line 73)
  - Arguments: self; text
- ChannelComponent.addNotification.factory — assignment (line 74)
- ChannelComponent.addNotification.message — assignment (line 75)
- ChannelComponent.getLastUnsentMessage — method (line 78)
  - Arguments: self
- ChannelComponent.getLastUnsentMessage.result — assignment (line 79)
- ChannelComponent.setLastUnsentMessage — method (line 82)
  - Arguments: self; message
- ChannelComponent.addMessage — method (line 85)
  - Arguments: self; message
- ChannelComponent.addCommand — method (line 88)
  - Arguments: self; cmd

## Imports and inheritance

- ChannelComponent -> __future__ (IMPORTS, line 2)
- ChannelComponent -> weakref (IMPORTS, line 3)
- ChannelComponent -> constants (IMPORTS, line 4)
- ChannelComponent -> debug_utils (IMPORTS, line 5)
- ChannelComponent -> gui.impl.gen (IMPORTS, line 6)
- ChannelComponent -> messenger.gui (IMPORTS, line 7)
- ChannelComponent -> messenger.gui.Scaleform.meta.ChannelComponentMeta (IMPORTS, line 8)
- ChannelComponent -> messenger.proto.bw_chat2.wrappers (IMPORTS, line 9)
- ChannelComponent.ChannelComponent -> ChannelComponentMeta (INHERITS, line 12)

## Function and method calls

- ChannelComponent.__init__ -> super().__init__ (line 15)
- ChannelComponent.__init__ -> super (line 15)
- ChannelComponent.__del__ -> LOG_DEBUG (line 19)
- ChannelComponent.setController -> controller.activate (line 22)
- ChannelComponent.setController -> events_dispatcher.notifyCarousel (line 23)
- ChannelComponent.setController -> controller.getChannel().getClientID (line 23)
- ChannelComponent.setController -> controller.getChannel (line 23)
- ChannelComponent.setController -> weakref.ref (line 24)
- ChannelComponent.setController -> self.as_setJoinedS (line 26)
- ChannelComponent.setController -> controller.isJoined (line 26)
- ChannelComponent.setController -> self.as_setLastUnsentMessageS (line 28)
- ChannelComponent.setController -> controller.getMemInputText (line 28)
- ChannelComponent.removeController -> self._controller (line 31)
- ChannelComponent.removeController -> self._controller().setMemInputText (line 32)
- ChannelComponent.removeController -> self._controller (line 32)
- ChannelComponent.removeController -> self.as_getLastUnsentMessageS (line 32)
- ChannelComponent.removeController -> self.as_setJoinedS (line 35)
- ChannelComponent.close -> self._controller (line 38)
- ChannelComponent.close -> ctrl.exit (line 40)
- ChannelComponent.minimize -> self._controller (line 43)
- ChannelComponent.minimize -> ctrl.setMemInputText (line 46)
- ChannelComponent.minimize -> self.as_getLastUnsentMessageS (line 46)
- ChannelComponent.minimize -> ctrl.deactivate (line 47)
- ChannelComponent.onLinkClick -> NotImplementedError (line 53)
- ChannelComponent.isJoined -> self._controller (line 57)
- ChannelComponent.isJoined -> self._controller().isJoined (line 58)
- ChannelComponent.isJoined -> self._controller (line 58)
- ChannelComponent.sendMessage -> self._controller (line 63)
- ChannelComponent.sendMessage -> self._controller().sendMessage (line 64)
- ChannelComponent.sendMessage -> self._controller (line 64)
- ChannelComponent.getHistory -> self._controller (line 69)
- ChannelComponent.getHistory -> join (line 70)
- ChannelComponent.getHistory -> self._controller().getHistory (line 70)
- ChannelComponent.getHistory -> self._controller (line 70)
- ChannelComponent.addNotification -> UnitDataFactory (line 74)
- ChannelComponent.addNotification -> factory.messageVO (line 75)
- ChannelComponent.addNotification -> factory.broadcastArgs (line 75)
- ChannelComponent.addNotification -> self._controller().addMessage (line 76)
- ChannelComponent.addNotification -> self._controller (line 76)
- ChannelComponent.setLastUnsentMessage -> LOG_DEBUG (line 83)
- ChannelComponent.addMessage -> self.as_addMessageS (line 86)

## Attribute access

- R.strings.messenger.dialogs.squadChannel [LOAD] (line 10)
- R.strings.messenger.dialogs [LOAD] (line 10)
- R.strings.messenger [LOAD] (line 10)
- R.strings [LOAD] (line 10)
- super().__init__ [LOAD] (line 15)
- self._controller [STORE] (line 16)
- controller.activate [LOAD] (line 22)
- events_dispatcher.notifyCarousel [LOAD] (line 23)
- controller.getChannel().getClientID [LOAD] (line 23)
- controller.getChannel [LOAD] (line 23)
- self._controller [STORE] (line 24)
- weakref.ref [LOAD] (line 24)
- self.flashObject [LOAD] (line 25)
- self.as_setJoinedS [LOAD] (line 26)
- controller.isJoined [LOAD] (line 26)
- self.flashObject [LOAD] (line 27)
- self.as_setLastUnsentMessageS [LOAD] (line 28)
- controller.getMemInputText [LOAD] (line 28)
- self.flashObject [LOAD] (line 31)
- self._controller [LOAD] (line 31)
- self._controller().setMemInputText [LOAD] (line 32)
- self._controller [LOAD] (line 32)
- self.as_getLastUnsentMessageS [LOAD] (line 32)
- self._controller [STORE] (line 33)
- self.flashObject [LOAD] (line 34)
- self.as_setJoinedS [LOAD] (line 35)
- self._controller [LOAD] (line 38)
- ctrl.exit [LOAD] (line 40)
- self._controller [LOAD] (line 43)
- self.flashObject [LOAD] (line 45)
- ctrl.setMemInputText [LOAD] (line 46)
- self.as_getLastUnsentMessageS [LOAD] (line 46)
- ctrl.deactivate [LOAD] (line 47)
- constants.CHAT_MESSAGE_MAX_LENGTH [LOAD] (line 50)
- self._controller [LOAD] (line 57)
- self._controller().isJoined [LOAD] (line 58)
- self._controller [LOAD] (line 58)
- self._controller [LOAD] (line 63)
- self._controller().sendMessage [LOAD] (line 64)
- self._controller [LOAD] (line 64)
- self._controller [LOAD] (line 69)
- join [LOAD] (line 70)
- self._controller().getHistory [LOAD] (line 70)
- self._controller [LOAD] (line 70)
- factory.messageVO [LOAD] (line 75)
- factory.broadcastArgs [LOAD] (line 75)
- self._controller().addMessage [LOAD] (line 76)
- self._controller [LOAD] (line 76)
- self.as_addMessageS [LOAD] (line 86)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in ChannelComponent.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in ChannelComponent.setController (line 24)
- IF in ChannelComponent.setController (line 25)
- IF in ChannelComponent.setController (line 27)
- IF in ChannelComponent.removeController (line 31)
- ATTRIBUTE_ASSIGNMENT in ChannelComponent.removeController (line 33)
- IF in ChannelComponent.removeController (line 34)
- IF in ChannelComponent.close (line 39)
- IF in ChannelComponent.minimize (line 44)
- IF in ChannelComponent.minimize (line 45)
- RETURN in ChannelComponent.getMessageMaxLength (line 50)
- RAISE in ChannelComponent.onLinkClick (line 53)
- IF in ChannelComponent.isJoined (line 57)
- RETURN in ChannelComponent.isJoined (line 59)
- IF in ChannelComponent.sendMessage (line 63)
- RETURN in ChannelComponent.sendMessage (line 65)
- IF in ChannelComponent.getHistory (line 69)
- RETURN in ChannelComponent.getHistory (line 71)
- RETURN in ChannelComponent.getLastUnsentMessage (line 80)

## Name references

- R in ChannelComponent (line 10)
- super in ChannelComponent.__init__ (line 15)
- ChannelComponent in ChannelComponent.__init__ (line 15)
- self in ChannelComponent.__init__ (line 15)
- self in ChannelComponent.__init__ (line 16)
- None in ChannelComponent.__init__ (line 16)
- LOG_DEBUG in ChannelComponent.__del__ (line 19)
- self in ChannelComponent.__del__ (line 19)
- controller in ChannelComponent.setController (line 22)
- events_dispatcher in ChannelComponent.setController (line 23)
- controller in ChannelComponent.setController (line 23)
- False in ChannelComponent.setController (line 23)
- self in ChannelComponent.setController (line 24)
- weakref in ChannelComponent.setController (line 24)
- controller in ChannelComponent.setController (line 24)
- self in ChannelComponent.setController (line 25)
- self in ChannelComponent.setController (line 26)
- controller in ChannelComponent.setController (line 26)
- self in ChannelComponent.setController (line 27)
- self in ChannelComponent.setController (line 28)
- controller in ChannelComponent.setController (line 28)
- self in ChannelComponent.removeController (line 31)
- self in ChannelComponent.removeController (line 31)
- self in ChannelComponent.removeController (line 32)
- self in ChannelComponent.removeController (line 32)
- self in ChannelComponent.removeController (line 33)
- None in ChannelComponent.removeController (line 33)
- self in ChannelComponent.removeController (line 34)
- self in ChannelComponent.removeController (line 35)
- False in ChannelComponent.removeController (line 35)
- self in ChannelComponent.close (line 38)
- ctrl in ChannelComponent.close (line 39)
- ctrl in ChannelComponent.close (line 40)
- self in ChannelComponent.minimize (line 43)
- ctrl in ChannelComponent.minimize (line 44)
- self in ChannelComponent.minimize (line 45)
- ctrl in ChannelComponent.minimize (line 46)
- self in ChannelComponent.minimize (line 46)
- ctrl in ChannelComponent.minimize (line 47)
- constants in ChannelComponent.getMessageMaxLength (line 50)
- NotImplementedError in ChannelComponent.onLinkClick (line 53)
- False in ChannelComponent.isJoined (line 56)
- self in ChannelComponent.isJoined (line 57)
- self in ChannelComponent.isJoined (line 58)
- isJoined in ChannelComponent.isJoined (line 59)
- False in ChannelComponent.sendMessage (line 62)
- self in ChannelComponent.sendMessage (line 63)
- self in ChannelComponent.sendMessage (line 64)
- message in ChannelComponent.sendMessage (line 64)
- result in ChannelComponent.sendMessage (line 65)
- self in ChannelComponent.getHistory (line 69)
- self in ChannelComponent.getHistory (line 70)
- result in ChannelComponent.getHistory (line 71)
- UnitDataFactory in ChannelComponent.addNotification (line 74)
- factory in ChannelComponent.addNotification (line 75)
- factory in ChannelComponent.addNotification (line 75)
- text in ChannelComponent.addNotification (line 75)
- self in ChannelComponent.addNotification (line 76)
- message in ChannelComponent.addNotification (line 76)
- False in ChannelComponent.addNotification (line 76)
- result in ChannelComponent.getLastUnsentMessage (line 80)
- LOG_DEBUG in ChannelComponent.setLastUnsentMessage (line 83)
- message in ChannelComponent.setLastUnsentMessage (line 83)
- self in ChannelComponent.setLastUnsentMessage (line 83)
- self in ChannelComponent.addMessage (line 86)
- message in ChannelComponent.addMessage (line 86)
