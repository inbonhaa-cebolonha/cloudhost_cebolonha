from cloudlink import server

cl = server()

print("Iniciando servidor CloudLink na porta 3000...")
cl.run(ip="0.0.0.0", port=3000)