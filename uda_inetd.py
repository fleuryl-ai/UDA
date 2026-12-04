#!/usr/bin/env python3
import os, socket, subprocess, sys

PORT = int(sys.argv[1])
SERVER = sys.argv[2:]

srv = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("::", PORT))
srv.listen(10)
print(f"Listening on port {PORT}...", flush=True)

while True:
    conn, addr = srv.accept()
    if os.fork() == 0:
        srv.close()
        os.dup2(conn.fileno(), 0)
        os.dup2(conn.fileno(), 1)
        conn.close()
        os.execv(SERVER[0], SERVER)
    conn.close()
