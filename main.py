agenda = {}

agenda["Ana"] = "51 99999-1111"
agenda["Bruno"] = "51 97999-1111"
agenda["Carla"] = "51 96999-1111"

print("Telefone de Ana: ", agenda["Ana"])
print("Telefone de Diego: ", agenda.get("Diego", "Não cadastrado."))

del agenda["Carla"]

print("\n==== Agenda ====")
for nome, telefone in agenda.items():
    print(f"{nome}: {telefone}")

print(f"\nTotal de contatos: {len(agenda)}")

if "Ana" in agenda:
    print("Ana está na agenda.")