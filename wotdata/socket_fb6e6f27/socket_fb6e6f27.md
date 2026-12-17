# _socket runtime API

- Module: _socket
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:52Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### _socket

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Implementation module for socket operations.

See the socket module for documentation.

Attributes JSON:
{
  "attribute_count": 144, 
  "attribute_names": [
    "AF_APPLETALK", 
    "AF_DECnet", 
    "AF_INET", 
    "AF_INET6", 
    "AF_IPX", 
    "AF_IRDA", 
    "AF_SNA", 
    "AF_UNSPEC", 
    "AI_ADDRCONFIG", 
    "AI_ALL", 
    "AI_CANONNAME", 
    "AI_NUMERICHOST", 
    "AI_NUMERICSERV", 
    "AI_PASSIVE", 
    "AI_V4MAPPED", 
    "CAPI", 
    "EAI_ADDRFAMILY", 
    "EAI_AGAIN", 
    "EAI_BADFLAGS", 
    "EAI_FAIL", 
    "EAI_FAMILY", 
    "EAI_MEMORY", 
    "EAI_NODATA", 
    "EAI_NONAME", 
    "EAI_SERVICE", 
    "EAI_SOCKTYPE", 
    "INADDR_ALLHOSTS_GROUP", 
    "INADDR_ANY", 
    "INADDR_BROADCAST", 
    "INADDR_LOOPBACK", 
    "INADDR_MAX_LOCAL_GROUP", 
    "INADDR_NONE", 
    "INADDR_UNSPEC_GROUP", 
    "IPPORT_RESERVED", 
    "IPPORT_USERRESERVED", 
    "IPPROTO_ICMP", 
    "IPPROTO_IP", 
    "IPPROTO_RAW", 
    "IPPROTO_TCP", 
    "IPPROTO_UDP", 
    "IPV6_CHECKSUM", 
    "IPV6_DONTFRAG", 
    "IPV6_HOPLIMIT", 
    "IPV6_HOPOPTS", 
    "IPV6_JOIN_GROUP", 
    "IPV6_LEAVE_GROUP", 
    "IPV6_MULTICAST_HOPS", 
    "IPV6_MULTICAST_IF", 
    "IPV6_MULTICAST_LOOP", 
    "IPV6_PKTINFO", 
    "IPV6_RECVRTHDR", 
    "IPV6_RECVTCLASS", 
    "IPV6_RTHDR", 
    "IPV6_TCLASS", 
    "IPV6_UNICAST_HOPS", 
    "IPV6_V6ONLY", 
    "IP_ADD_MEMBERSHIP", 
    "IP_DROP_MEMBERSHIP", 
    "IP_HDRINCL", 
    "IP_MULTICAST_IF", 
    "IP_MULTICAST_LOOP", 
    "IP_MULTICAST_TTL", 
    "IP_OPTIONS", 
    "IP_RECVDSTADDR", 
    "IP_TOS", 
    "IP_TTL", 
    "MSG_CTRUNC", 
    "MSG_DONTROUTE", 
    "MSG_OOB", 
    "MSG_PEEK", 
    "MSG_TRUNC", 
    "NI_DGRAM", 
    "NI_MAXHOST", 
    "NI_MAXSERV", 
    "NI_NAMEREQD", 
    "NI_NOFQDN", 
    "NI_NUMERICHOST", 
    "NI_NUMERICSERV", 
    "RCVALL_MAX", 
    "RCVALL_OFF", 
    "RCVALL_ON", 
    "RCVALL_SOCKETLEVELONLY", 
    "SHUT_RD", 
    "SHUT_RDWR", 
    "SHUT_WR", 
    "SIO_KEEPALIVE_VALS", 
    "SIO_RCVALL", 
    "SOCK_DGRAM", 
    "SOCK_RAW", 
    "SOCK_RDM", 
    "SOCK_SEQPACKET", 
    "SOCK_STREAM", 
    "SOL_IP", 
    "SOL_SOCKET", 
    "SOL_TCP", 
    "SOL_UDP", 
    "SOMAXCONN", 
    "SO_ACCEPTCONN", 
    "SO_BROADCAST", 
    "SO_DEBUG", 
    "SO_DONTROUTE", 
    "SO_ERROR", 
    "SO_EXCLUSIVEADDRUSE", 
    "SO_KEEPALIVE", 
    "SO_LINGER", 
    "SO_OOBINLINE", 
    "SO_RCVBUF", 
    "SO_RCVLOWAT", 
    "SO_RCVTIMEO", 
    "SO_REUSEADDR", 
    "SO_SNDBUF", 
    "SO_SNDLOWAT", 
    "SO_SNDTIMEO", 
    "SO_TYPE", 
    "SO_USELOOPBACK", 
    "SocketType", 
    "TCP_KEEPCNT", 
    "TCP_KEEPIDLE", 
    "TCP_KEEPINTVL", 
    "TCP_MAXSEG", 
    "TCP_NODELAY", 
    "error", 
    "gaierror", 
    "getaddrinfo", 
    "getdefaulttimeout", 
    "gethostbyaddr", 
    "gethostbyname", 
    "gethostbyname_ex", 
    "gethostname", 
    "getnameinfo", 
    "getprotobyname", 
    "getservbyname", 
    "getservbyport", 
    "has_ipv6", 
    "herror", 
    "htonl", 
    "htons", 
    "inet_aton", 
    "inet_ntoa", 
    "ntohl", 
    "ntohs", 
    "setdefaulttimeout", 
    "socket", 
    "timeout"
  ]
}

### _socket.AF_APPLETALK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_DECnet

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_INET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_INET6

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_IPX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_IRDA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_SNA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AF_UNSPEC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_ADDRCONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_CANONNAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_NUMERICHOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_NUMERICSERV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_PASSIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.AI_V4MAPPED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_ADDRFAMILY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_AGAIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_BADFLAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_FAIL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_FAMILY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_MEMORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_NODATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_NONAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_SERVICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.EAI_SOCKTYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_ALLHOSTS_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_ANY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_BROADCAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_LOOPBACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_MAX_LOCAL_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_NONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.INADDR_UNSPEC_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPORT_RESERVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPORT_USERRESERVED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPROTO_ICMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPROTO_IP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPROTO_RAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPROTO_TCP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPPROTO_UDP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_CHECKSUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_DONTFRAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_HOPLIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_HOPOPTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_JOIN_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_LEAVE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_MULTICAST_HOPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_MULTICAST_IF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_MULTICAST_LOOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_PKTINFO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_RECVRTHDR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_RECVTCLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_RTHDR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_TCLASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_UNICAST_HOPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IPV6_V6ONLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_ADD_MEMBERSHIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_DROP_MEMBERSHIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_HDRINCL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_MULTICAST_IF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_MULTICAST_LOOP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_MULTICAST_TTL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_OPTIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_RECVDSTADDR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_TOS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.IP_TTL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.MSG_CTRUNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.MSG_DONTROUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.MSG_OOB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.MSG_PEEK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.MSG_TRUNC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_DGRAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_MAXHOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_MAXSERV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_NAMEREQD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_NOFQDN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_NUMERICHOST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.NI_NUMERICSERV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.RCVALL_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.RCVALL_OFF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.RCVALL_ON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.RCVALL_SOCKETLEVELONLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SHUT_RD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SHUT_RDWR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SHUT_WR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOCK_DGRAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOCK_RAW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOCK_RDM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOCK_SEQPACKET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOCK_STREAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOL_IP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOL_SOCKET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOL_TCP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOL_UDP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SOMAXCONN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_ACCEPTCONN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_BROADCAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_DEBUG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_DONTROUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_EXCLUSIVEADDRUSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_KEEPALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_LINGER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_OOBINLINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_RCVBUF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_RCVLOWAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_RCVTIMEO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_REUSEADDR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_SNDBUF

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_SNDLOWAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_SNDTIMEO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SO_USELOOPBACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.SocketType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

socket([family[, type[, proto]]]) -> socket object

Open a socket of the given type.  The family argument specifies the
address family; it defaults to AF_INET.  The type argument specifies
whether this is a stream (SOCK_STREAM, this is the default)
or datagram (SOCK_DGRAM) socket.  The protocol argument defaults to 0,
specifying the default protocol.  Keyword arguments are accepted.

A socket object represents one endpoint of a network connection.

Methods of socket objects (keyword arguments not allowed):

accept() -- accept a connection, returning new socket and client address
bind(addr) -- bind the socket to a local address
close() -- close the socket
connect(addr) -- connect the socket to a remote address
connect_ex(addr) -- connect, return an error code instead of an exception
dup() -- return a new socket object identical to the current one [*]
fileno() -- return underlying file descriptor
getpeername() -- return remote address [*]
getsockname() -- return local address
getsockopt(level, optname[, buflen]) -- get socket options
gettimeout() -- return timeout or None
listen(n) -- start listening for incoming connections
makefile([mode, [bufsize]]) -- return a file object for the socket [*]
recv(buflen[, flags]) -- receive data
recv_into(buffer[, nbytes[, flags]]) -- receive data (into a buffer)
recvfrom(buflen[, flags]) -- receive data and sender's address
recvfrom_into(buffer[, nbytes, [, flags])
  -- receive data and sender's address (into a buffer)
sendall(data[, flags]) -- send all data
send(data[, flags]) -- send data, may not send all of it
sendto(data[, flags], addr) -- send data to a given address
setblocking(0 | 1) -- set or clear the blocking I/O flag
setsockopt(level, optname, value) -- set socket options
settimeout(None | float) -- set or clear the timeout
shutdown(how) -- shut down traffic in one or both directions

 [*] not available on all platforms!

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "accept", 
    "bind", 
    "close", 
    "connect", 
    "connect_ex", 
    "family", 
    "fileno", 
    "getpeername", 
    "getsockname", 
    "getsockopt", 
    "gettimeout", 
    "ioctl", 
    "listen", 
    "proto", 
    "recv", 
    "recv_into", 
    "recvfrom", 
    "recvfrom_into", 
    "send", 
    "sendall", 
    "sendto", 
    "setblocking", 
    "setsockopt", 
    "settimeout", 
    "shutdown", 
    "timeout", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _socket.TCP_KEEPCNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.TCP_KEEPIDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.TCP_KEEPINTVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.TCP_MAXSEG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.TCP_NODELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### _socket.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### _socket.gaierror

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "socket.error"
  ]
}

### _socket.getaddrinfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getaddrinfo(host, port [, family, socktype, proto, flags])
    -> list of (family, socktype, proto, canonname, sockaddr)

Resolve host and port into addrinfo struct.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getaddrinfo(host, port [, family, socktype, proto, flags])\n    -> list of (family, socktype, proto, canonname, sockaddr)\n\nResolve host and port into addrinfo struct.", 
    "kind": "native_callable"
  }
}

### _socket.getdefaulttimeout

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getdefaulttimeout() -> timeout

Returns the default timeout in seconds (float) for new socket objects.
A value of None indicates that new socket objects have no timeout.
When the socket module is first imported, the default is None.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getdefaulttimeout() -> timeout\n\nReturns the default timeout in seconds (float) for new socket objects.\nA value of None indicates that new socket objects have no timeout.\nWhen the socket module is first imported, the default is None.", 
    "kind": "native_callable"
  }
}

### _socket.gethostbyaddr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gethostbyaddr(host) -> (name, aliaslist, addresslist)

Return the true host name, a list of aliases, and a list of IP addresses,
for a host.  The host argument is a string giving a host name or IP number.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gethostbyaddr(host) -> (name, aliaslist, addresslist)\n\nReturn the true host name, a list of aliases, and a list of IP addresses,\nfor a host.  The host argument is a string giving a host name or IP number.", 
    "kind": "native_callable"
  }
}

### _socket.gethostbyname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gethostbyname(host) -> address

Return the IP address (a string of the form '255.255.255.255') for a host.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gethostbyname(host) -> address\n\nReturn the IP address (a string of the form '255.255.255.255') for a host.", 
    "kind": "native_callable"
  }
}

### _socket.gethostbyname_ex

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gethostbyname_ex(host) -> (name, aliaslist, addresslist)

Return the true host name, a list of aliases, and a list of IP addresses,
for a host.  The host argument is a string giving a host name or IP number.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gethostbyname_ex(host) -> (name, aliaslist, addresslist)\n\nReturn the true host name, a list of aliases, and a list of IP addresses,\nfor a host.  The host argument is a string giving a host name or IP number.", 
    "kind": "native_callable"
  }
}

### _socket.gethostname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gethostname() -> string

Return the current host name.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gethostname() -> string\n\nReturn the current host name.", 
    "kind": "native_callable"
  }
}

### _socket.getnameinfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getnameinfo(sockaddr, flags) --> (host, port)

Get host and port for a sockaddr.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getnameinfo(sockaddr, flags) --> (host, port)\n\nGet host and port for a sockaddr.", 
    "kind": "native_callable"
  }
}

### _socket.getprotobyname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getprotobyname(name) -> integer

Return the protocol number for the named protocol.  (Rarely used.)

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getprotobyname(name) -> integer\n\nReturn the protocol number for the named protocol.  (Rarely used.)", 
    "kind": "native_callable"
  }
}

### _socket.getservbyname

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getservbyname(servicename[, protocolname]) -> integer

Return a port number from a service name and protocol name.
The optional protocol name, if given, should be 'tcp' or 'udp',
otherwise any protocol will match.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getservbyname(servicename[, protocolname]) -> integer\n\nReturn a port number from a service name and protocol name.\nThe optional protocol name, if given, should be 'tcp' or 'udp',\notherwise any protocol will match.", 
    "kind": "native_callable"
  }
}

### _socket.getservbyport

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getservbyport(port[, protocolname]) -> string

Return the service name from a port number and protocol name.
The optional protocol name, if given, should be 'tcp' or 'udp',
otherwise any protocol will match.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getservbyport(port[, protocolname]) -> string\n\nReturn the service name from a port number and protocol name.\nThe optional protocol name, if given, should be 'tcp' or 'udp',\notherwise any protocol will match.", 
    "kind": "native_callable"
  }
}

### _socket.has_ipv6

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### _socket.herror

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "socket.error"
  ]
}

### _socket.htonl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

htonl(integer) -> integer

Convert a 32-bit integer from host to network byte order.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "htonl(integer) -> integer\n\nConvert a 32-bit integer from host to network byte order.", 
    "kind": "native_callable"
  }
}

### _socket.htons

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

htons(integer) -> integer

Convert a 16-bit integer from host to network byte order.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "htons(integer) -> integer\n\nConvert a 16-bit integer from host to network byte order.", 
    "kind": "native_callable"
  }
}

### _socket.inet_aton

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

inet_aton(string) -> packed 32-bit IP representation

Convert an IP address in string format (123.45.67.89) to the 32-bit packed
binary format used in low-level network functions.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "inet_aton(string) -> packed 32-bit IP representation\n\nConvert an IP address in string format (123.45.67.89) to the 32-bit packed\nbinary format used in low-level network functions.", 
    "kind": "native_callable"
  }
}

### _socket.inet_ntoa

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

inet_ntoa(packed_ip) -> ip_address_string

Convert an IP address from 32-bit packed binary format to string format

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "inet_ntoa(packed_ip) -> ip_address_string\n\nConvert an IP address from 32-bit packed binary format to string format", 
    "kind": "native_callable"
  }
}

### _socket.ntohl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ntohl(integer) -> integer

Convert a 32-bit integer from network to host byte order.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ntohl(integer) -> integer\n\nConvert a 32-bit integer from network to host byte order.", 
    "kind": "native_callable"
  }
}

### _socket.ntohs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ntohs(integer) -> integer

Convert a 16-bit integer from network to host byte order.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ntohs(integer) -> integer\n\nConvert a 16-bit integer from network to host byte order.", 
    "kind": "native_callable"
  }
}

### _socket.setdefaulttimeout

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setdefaulttimeout(timeout)

Set the default timeout in seconds (float) for new socket objects.
A value of None indicates that new socket objects have no timeout.
When the socket module is first imported, the default is None.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setdefaulttimeout(timeout)\n\nSet the default timeout in seconds (float) for new socket objects.\nA value of None indicates that new socket objects have no timeout.\nWhen the socket module is first imported, the default is None.", 
    "kind": "native_callable"
  }
}

### _socket.socket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

socket([family[, type[, proto]]]) -> socket object

Open a socket of the given type.  The family argument specifies the
address family; it defaults to AF_INET.  The type argument specifies
whether this is a stream (SOCK_STREAM, this is the default)
or datagram (SOCK_DGRAM) socket.  The protocol argument defaults to 0,
specifying the default protocol.  Keyword arguments are accepted.

A socket object represents one endpoint of a network connection.

Methods of socket objects (keyword arguments not allowed):

accept() -- accept a connection, returning new socket and client address
bind(addr) -- bind the socket to a local address
close() -- close the socket
connect(addr) -- connect the socket to a remote address
connect_ex(addr) -- connect, return an error code instead of an exception
dup() -- return a new socket object identical to the current one [*]
fileno() -- return underlying file descriptor
getpeername() -- return remote address [*]
getsockname() -- return local address
getsockopt(level, optname[, buflen]) -- get socket options
gettimeout() -- return timeout or None
listen(n) -- start listening for incoming connections
makefile([mode, [bufsize]]) -- return a file object for the socket [*]
recv(buflen[, flags]) -- receive data
recv_into(buffer[, nbytes[, flags]]) -- receive data (into a buffer)
recvfrom(buflen[, flags]) -- receive data and sender's address
recvfrom_into(buffer[, nbytes, [, flags])
  -- receive data and sender's address (into a buffer)
sendall(data[, flags]) -- send all data
send(data[, flags]) -- send data, may not send all of it
sendto(data[, flags], addr) -- send data to a given address
setblocking(0 | 1) -- set or clear the blocking I/O flag
setsockopt(level, optname, value) -- set socket options
settimeout(None | float) -- set or clear the timeout
shutdown(how) -- shut down traffic in one or both directions

 [*] not available on all platforms!

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "accept", 
    "bind", 
    "close", 
    "connect", 
    "connect_ex", 
    "family", 
    "fileno", 
    "getpeername", 
    "getsockname", 
    "getsockopt", 
    "gettimeout", 
    "ioctl", 
    "listen", 
    "proto", 
    "recv", 
    "recv_into", 
    "recvfrom", 
    "recvfrom_into", 
    "send", 
    "sendall", 
    "sendto", 
    "setblocking", 
    "setsockopt", 
    "settimeout", 
    "shutdown", 
    "timeout", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### _socket.timeout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "socket.error"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- _socket.SocketType — INHERITS → __builtin__.object (Runtime class __bases__)
- _socket.error — INHERITS → exceptions.IOError (Runtime class __bases__)
- _socket.gaierror — INHERITS → socket.error (Runtime class __bases__)
- _socket.herror — INHERITS → socket.error (Runtime class __bases__)
- _socket.socket — INHERITS → __builtin__.object (Runtime class __bases__)
- _socket.timeout — INHERITS → socket.error (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:52Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 6 relationships.
