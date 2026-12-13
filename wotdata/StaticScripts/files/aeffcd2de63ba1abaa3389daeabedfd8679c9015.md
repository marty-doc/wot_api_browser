# Static script analysis

- Source: scripts/client/VOIP/VOIPHandler.py
- Source type: loose
- Package: 
- SHA-1: ead30e86855d4eb38a328dda49e9b141e0e091d1
- Status: **SOURCE_PARSED**
- Module: VOIPHandler

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 5)
- MESSAGE_IDS — assignment (line 6)
- MSG_VOIP_INITED — assignment (line 7)
- MSG_VOIP_DESTROYED — assignment (line 9)
- MSG_CAPTURE_DEVICES — assignment (line 11)
- MSG_SET_CAPTURE_DEVICE — assignment (line 13)
- MSG_SET_LOCAL_SPEAKER_VOLUME — assignment (line 15)
- MSG_SET_LOCAL_MIC_VOLUME — assignment (line 17)
- MSG_MUTE_LOCAL_MIC — assignment (line 19)
- MSG_LOGIN_STATE_CHANGE — assignment (line 21)
- MSG_SESSION_ADDED — assignment (line 23)
- MSG_SESSION_REMOVED — assignment (line 25)
- MSG_NETWORK_TEST — assignment (line 27)
- MSG_PARTICIPANT_ADDED — assignment (line 29)
- MSG_PARTICIPANT_REMOVED — assignment (line 31)
- MSG_PARTICIPANT_UPDATED — assignment (line 33)
- MSG_LOG — assignment (line 35)
- VOIPHandler — class (line 38)
  - Bases: object
- VOIPHandler.__init__ — method (line 40)
  - Arguments: self
- VOIPHandler.onVoipInited — method (line 43)
  - Arguments: self; data
- VOIPHandler.onVoipDestroyed — method (line 46)
  - Arguments: self; data
- VOIPHandler.onCaptureDevicesArrived — method (line 49)
  - Arguments: self; data
- VOIPHandler.onSetCaptureDevice — method (line 52)
  - Arguments: self; data
- VOIPHandler.onSetLocalSpeakerVolume — method (line 55)
  - Arguments: self; data
- VOIPHandler.onSetLocalMicVolume — method (line 58)
  - Arguments: self; data
- VOIPHandler.onMuteLocalMic — method (line 61)
  - Arguments: self; data
- VOIPHandler.onLoginStateChange — method (line 64)
  - Arguments: self; data
- VOIPHandler.onSessionAdded — method (line 67)
  - Arguments: self; data
- VOIPHandler.onSessionRemoved — method (line 70)
  - Arguments: self; data
- VOIPHandler.onNetworkTest — method (line 73)
  - Arguments: self; data
- VOIPHandler.onParticipantAdded — method (line 76)
  - Arguments: self; data
- VOIPHandler.onParticipantRemoved — method (line 79)
  - Arguments: self; data
- VOIPHandler.onParticipantUpdated — method (line 82)
  - Arguments: self; data
- VOIPHandler.onLog — method (line 85)
  - Arguments: self; data
- VOIPHandler.__call__ — method (line 88)
  - Arguments: self; message; data
  - Defaults: Name(id='None', ctx=Load())
  - Decorators: Name(id='noexcept', ctx=Load())
- VOIPHandler.__call__.data — assignment (line 91)

## Imports and inheritance

- VOIPHandler -> __future__ (IMPORTS, line 2)
- VOIPHandler -> logging (IMPORTS, line 3)
- VOIPHandler -> wotdecorators (IMPORTS, line 4)
- VOIPHandler.VOIPHandler -> object (INHERITS, line 38)

## Function and method calls

- VOIPHandler -> logging.getLogger (line 5)
- VOIPHandler.__call__ -> _logger.debug (line 93)
- VOIPHandler.__call__ -> self.onVoipInited (line 95)
- VOIPHandler.__call__ -> self.onVoipDestroyed (line 97)
- VOIPHandler.__call__ -> self.onCaptureDevicesArrived (line 99)
- VOIPHandler.__call__ -> self.onSetCaptureDevice (line 101)
- VOIPHandler.__call__ -> self.onSetLocalSpeakerVolume (line 103)
- VOIPHandler.__call__ -> self.onSetLocalMicVolume (line 105)
- VOIPHandler.__call__ -> self.onMuteLocalMic (line 107)
- VOIPHandler.__call__ -> self.onLoginStateChange (line 109)
- VOIPHandler.__call__ -> self.onSessionAdded (line 111)
- VOIPHandler.__call__ -> self.onSessionRemoved (line 113)
- VOIPHandler.__call__ -> self.onNetworkTest (line 115)
- VOIPHandler.__call__ -> self.onParticipantAdded (line 117)
- VOIPHandler.__call__ -> self.onParticipantRemoved (line 119)
- VOIPHandler.__call__ -> self.onParticipantUpdated (line 121)
- VOIPHandler.__call__ -> self.onLog (line 123)

## Attribute access

- logging.getLogger [LOAD] (line 5)
- _logger.debug [LOAD] (line 93)
- self.onVoipInited [LOAD] (line 95)
- self.onVoipDestroyed [LOAD] (line 97)
- self.onCaptureDevicesArrived [LOAD] (line 99)
- self.onSetCaptureDevice [LOAD] (line 101)
- self.onSetLocalSpeakerVolume [LOAD] (line 103)
- self.onSetLocalMicVolume [LOAD] (line 105)
- self.onMuteLocalMic [LOAD] (line 107)
- self.onLoginStateChange [LOAD] (line 109)
- self.onSessionAdded [LOAD] (line 111)
- self.onSessionRemoved [LOAD] (line 113)
- self.onNetworkTest [LOAD] (line 115)
- self.onParticipantAdded [LOAD] (line 117)
- self.onParticipantRemoved [LOAD] (line 119)
- self.onParticipantUpdated [LOAD] (line 121)
- self.onLog [LOAD] (line 123)

## Control flow and exception handling

- IF in VOIPHandler.__call__ (line 90)
- IF in VOIPHandler.__call__ (line 92)
- IF in VOIPHandler.__call__ (line 94)
- IF in VOIPHandler.__call__ (line 96)
- IF in VOIPHandler.__call__ (line 98)
- IF in VOIPHandler.__call__ (line 100)
- IF in VOIPHandler.__call__ (line 102)
- IF in VOIPHandler.__call__ (line 104)
- IF in VOIPHandler.__call__ (line 106)
- IF in VOIPHandler.__call__ (line 108)
- IF in VOIPHandler.__call__ (line 110)
- IF in VOIPHandler.__call__ (line 112)
- IF in VOIPHandler.__call__ (line 114)
- IF in VOIPHandler.__call__ (line 116)
- IF in VOIPHandler.__call__ (line 118)
- IF in VOIPHandler.__call__ (line 120)
- IF in VOIPHandler.__call__ (line 122)
- RETURN in VOIPHandler.__call__ (line 124)

## Name references

- logging in VOIPHandler (line 5)
- __name__ in VOIPHandler (line 5)
- MESSAGE_IDS in VOIPHandler (line 8)
- MSG_VOIP_INITED in VOIPHandler (line 8)
- MESSAGE_IDS in VOIPHandler (line 10)
- MSG_VOIP_DESTROYED in VOIPHandler (line 10)
- MESSAGE_IDS in VOIPHandler (line 12)
- MSG_CAPTURE_DEVICES in VOIPHandler (line 12)
- MESSAGE_IDS in VOIPHandler (line 14)
- MSG_SET_CAPTURE_DEVICE in VOIPHandler (line 14)
- MESSAGE_IDS in VOIPHandler (line 16)
- MSG_SET_LOCAL_SPEAKER_VOLUME in VOIPHandler (line 16)
- MESSAGE_IDS in VOIPHandler (line 18)
- MSG_SET_LOCAL_MIC_VOLUME in VOIPHandler (line 18)
- MESSAGE_IDS in VOIPHandler (line 20)
- MSG_MUTE_LOCAL_MIC in VOIPHandler (line 20)
- MESSAGE_IDS in VOIPHandler (line 22)
- MSG_LOGIN_STATE_CHANGE in VOIPHandler (line 22)
- MESSAGE_IDS in VOIPHandler (line 24)
- MSG_SESSION_ADDED in VOIPHandler (line 24)
- MESSAGE_IDS in VOIPHandler (line 26)
- MSG_SESSION_REMOVED in VOIPHandler (line 26)
- MESSAGE_IDS in VOIPHandler (line 28)
- MSG_NETWORK_TEST in VOIPHandler (line 28)
- MESSAGE_IDS in VOIPHandler (line 30)
- MSG_PARTICIPANT_ADDED in VOIPHandler (line 30)
- MESSAGE_IDS in VOIPHandler (line 32)
- MSG_PARTICIPANT_REMOVED in VOIPHandler (line 32)
- MESSAGE_IDS in VOIPHandler (line 34)
- MSG_PARTICIPANT_UPDATED in VOIPHandler (line 34)
- MESSAGE_IDS in VOIPHandler (line 36)
- MSG_LOG in VOIPHandler (line 36)
- data in VOIPHandler.__call__ (line 90)
- None in VOIPHandler.__call__ (line 90)
- message in VOIPHandler.__call__ (line 92)
- MSG_PARTICIPANT_UPDATED in VOIPHandler.__call__ (line 92)
- _logger in VOIPHandler.__call__ (line 93)
- message in VOIPHandler.__call__ (line 93)
- MESSAGE_IDS in VOIPHandler.__call__ (line 93)
- message in VOIPHandler.__call__ (line 93)
- data in VOIPHandler.__call__ (line 93)
- message in VOIPHandler.__call__ (line 94)
- MSG_VOIP_INITED in VOIPHandler.__call__ (line 94)
- self in VOIPHandler.__call__ (line 95)
- data in VOIPHandler.__call__ (line 95)
- message in VOIPHandler.__call__ (line 96)
- MSG_VOIP_DESTROYED in VOIPHandler.__call__ (line 96)
- self in VOIPHandler.__call__ (line 97)
- data in VOIPHandler.__call__ (line 97)
- message in VOIPHandler.__call__ (line 98)
- MSG_CAPTURE_DEVICES in VOIPHandler.__call__ (line 98)
- self in VOIPHandler.__call__ (line 99)
- data in VOIPHandler.__call__ (line 99)
- message in VOIPHandler.__call__ (line 100)
- MSG_SET_CAPTURE_DEVICE in VOIPHandler.__call__ (line 100)
- self in VOIPHandler.__call__ (line 101)
- data in VOIPHandler.__call__ (line 101)
- message in VOIPHandler.__call__ (line 102)
- MSG_SET_LOCAL_SPEAKER_VOLUME in VOIPHandler.__call__ (line 102)
- self in VOIPHandler.__call__ (line 103)
- data in VOIPHandler.__call__ (line 103)
- message in VOIPHandler.__call__ (line 104)
- MSG_SET_LOCAL_MIC_VOLUME in VOIPHandler.__call__ (line 104)
- self in VOIPHandler.__call__ (line 105)
- data in VOIPHandler.__call__ (line 105)
- message in VOIPHandler.__call__ (line 106)
- MSG_MUTE_LOCAL_MIC in VOIPHandler.__call__ (line 106)
- self in VOIPHandler.__call__ (line 107)
- data in VOIPHandler.__call__ (line 107)
- message in VOIPHandler.__call__ (line 108)
- MSG_LOGIN_STATE_CHANGE in VOIPHandler.__call__ (line 108)
- self in VOIPHandler.__call__ (line 109)
- data in VOIPHandler.__call__ (line 109)
- message in VOIPHandler.__call__ (line 110)
- MSG_SESSION_ADDED in VOIPHandler.__call__ (line 110)
- self in VOIPHandler.__call__ (line 111)
- data in VOIPHandler.__call__ (line 111)
- message in VOIPHandler.__call__ (line 112)
- MSG_SESSION_REMOVED in VOIPHandler.__call__ (line 112)
- self in VOIPHandler.__call__ (line 113)
- data in VOIPHandler.__call__ (line 113)
- message in VOIPHandler.__call__ (line 114)
- MSG_NETWORK_TEST in VOIPHandler.__call__ (line 114)
- self in VOIPHandler.__call__ (line 115)
- data in VOIPHandler.__call__ (line 115)
- message in VOIPHandler.__call__ (line 116)
- MSG_PARTICIPANT_ADDED in VOIPHandler.__call__ (line 116)
- self in VOIPHandler.__call__ (line 117)
- data in VOIPHandler.__call__ (line 117)
- message in VOIPHandler.__call__ (line 118)
- MSG_PARTICIPANT_REMOVED in VOIPHandler.__call__ (line 118)
- self in VOIPHandler.__call__ (line 119)
- data in VOIPHandler.__call__ (line 119)
- message in VOIPHandler.__call__ (line 120)
- MSG_PARTICIPANT_UPDATED in VOIPHandler.__call__ (line 120)
- self in VOIPHandler.__call__ (line 121)
- data in VOIPHandler.__call__ (line 121)
- message in VOIPHandler.__call__ (line 122)
- MSG_LOG in VOIPHandler.__call__ (line 122)
- self in VOIPHandler.__call__ (line 123)
- data in VOIPHandler.__call__ (line 123)
