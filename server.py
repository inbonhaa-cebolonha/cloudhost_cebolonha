import os
from cloudlink import server
from cloudlink.server.protocols import clpv4

cl = server()
cl.logging.basicConfig(level=cl.logging.INFO)
clpv4(cl)

port = int(os.environ.get("PORT", 10000))
print(f"Iniciando na porta {port}")
cl.run(ip="0.0.0.0", port=port)
