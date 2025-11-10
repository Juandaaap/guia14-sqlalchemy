from controlador import operaciones

def mostrar_menu() -> None:
    while True:
        print("\n--- GESTOR DE LIBROS (ORM) ---")
        print("1. Agregar libro")
        print("2. Listar todos")
        print("3. Buscar por autor")
        print("4. Actualizar precio por título")
        print("5. Eliminar por título")
        print("6. Salir")

        op = input("Seleccione una opción: ").strip()

        if op == "1":
            t = input("Título: ").strip()
            a = input("Autor: ").strip()
            try:
                p = float(input("Precio: ").strip())
            except ValueError:
                print("Precio inválido. Intenta de nuevo.")
                continue
            operaciones.agregar(t, a, p)

        elif op == "2":
            libros = operaciones.listar()
            if libros:
                print("\nID | Título | Autor | Precio")
                print("-------------------------------")
                for x in libros:
                    print(f"{x.id:<3} {x.titulo:<25} {x.autor:<20} {x.precio:>8.2f}")
            else:
                print("No hay registros.")

        elif op == "3":
            a = input("Autor: ").strip()
            libros = operaciones.buscar_por_autor(a)
            if libros:
                for x in libros:
                    print(x)
            else:
                print("No se encontraron registros.")

        elif op == "4":
            t = input("Título: ").strip()
            try:
                np = float(input("Nuevo precio: ").strip())
            except ValueError:
                print("Precio inválido.")
                continue
            actualizado = operaciones.actualizar_precio(t, np)
            print("Actualizado." if actualizado else "No se encontró el título.")

        elif op == "5":
            t = input("Título a eliminar: ").strip()
            n = operaciones.eliminar_por_titulo(t)
            print(f"Registros eliminados: {n}")

        elif op == "6":
            print("Fin de la sesión.")
            break

        else:
            print("Opción no válida.")

if __name__ == "__main__":
    mostrar_menu()
