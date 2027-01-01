"""Linux-only. Add restrictions to this worker before importing native libraries.
Fail closed when unavailable. Does not change the parent or system policy.
"""
import ctypes as ct
import errno, os, socket, sys

def restrict_network():
    if not sys.platform.startswith("linux") or len(os.listdir("/proc/self/task"))!=1:
        raise RuntimeError("Use a new single-threaded Linux worker")
    for fd in os.listdir("/proc/self/fd"):
        try: dest=os.readlink("/proc/self/fd/"+fd)
        except FileNotFoundError: continue
        if dest.startswith("socket:"):raise RuntimeError("Unexpected inherited socket")
    lib=ct.CDLL("libseccomp.so.2")
    lib.seccomp_init.argtypes=[ct.c_uint32]
    lib.seccomp_init.restype=ct.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes=[ct.c_char_p]
    lib.seccomp_syscall_resolve_name.restype=ct.c_int
    lib.seccomp_rule_add.argtypes=[ct.c_void_p,ct.c_uint32,ct.c_int,ct.c_uint]
    lib.seccomp_load.argtypes=[ct.c_void_p]
    lib.seccomp_release.argtypes=[ct.c_void_p]
    lib.seccomp_release.restype=None
    context=lib.seccomp_init(0x7fff0000)
    if not context:raise RuntimeError('Cannot initialize network restrictions')
    try:
        for name in ('socket','connect','sendto','sendmsg','sendmmsg','io_uring_setup'):
            call=lib.seccomp_syscall_resolve_name(name.encode())
            if call<0 or lib.seccomp_rule_add(context,0x00050000|errno.EPERM,call,0)!=0:
                raise RuntimeError('Cannot deny '+name)
        if lib.seccomp_load(context)!=0:raise RuntimeError('Cannot apply network restrictions')
    finally:
        lib.seccomp_release(context)
    for family in (socket.AF_INET,socket.AF_INET6):
        try:s=socket.socket(family,socket.SOCK_STREAM)
        except PermissionError:continue
        s.close()
        raise RuntimeError('Network isolation not verified')
if __name__=="__main__":
    restrict_network()
    print("Worker denied IPv4 and IPv6 sockets")
